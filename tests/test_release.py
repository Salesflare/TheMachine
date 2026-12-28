"""Signed releases (scripts/release.py): only a release tag signed with the pinned key is installed."""
import contextlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import types
import unittest
import zipfile
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('release', HERE / 'scripts' / 'release.py')
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)
spec = importlib.util.spec_from_file_location('skill_package', HERE / 'scripts' / 'skill_package.py')
skill_package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(skill_package)
WHO = ['-c', 'user.name=t', '-c', 'user.email=t@example.invalid']


REQUIRE_GREEN = release.require_green_tests  # the tests below patch it out; one calls it itself


class FakeClock:
    """time for release.wait_for: sleep moves the clock on."""
    now = 0.0

    def time(self):
        return self.now

    def sleep(self, seconds):
        self.now += seconds


def run(*args, cwd):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


class Releases(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.key, self.other = self.tmp / 'key', self.tmp / 'other'
        for k in (self.key, self.other):
            run('ssh-keygen', '-q', '-t', 'ed25519', '-N', '', '-C', 'test', '-f', str(k), cwd=self.tmp)
        self.origin, self.app = self.tmp / 'origin', self.tmp / 'app'
        self.origin.mkdir()
        run('git', 'init', '-q', '-b', 'main', cwd=self.origin)
        self.commit('one')
        run('git', 'clone', '-q', str(self.origin), str(self.app), cwd=self.tmp)
        (self.app / 'deploy').mkdir()
        self.signers = f'{release.PRINCIPAL} namespaces="git" {" ".join((self.key.with_suffix(".pub")).read_text().split()[:2])}\n'
        (self.app / 'deploy' / 'release-signers').write_text(self.signers)
        patch = mock.patch.multiple(release, ROOT=self.app, SIGNERS=self.app / 'deploy' / 'release-signers')
        patch.start()
        self.addCleanup(patch.stop)
        gate = mock.patch.object(release, 'require_release_scan', return_value={'gate_passed': True})
        self.gate = gate.start()
        self.addCleanup(gate.stop)
        green = mock.patch.object(release, 'require_green_tests', return_value=None)
        self.green = green.start()
        self.addCleanup(green.stop)

    def commit(self, text):
        (self.origin / 'app.py').write_text(text)
        run('git', 'add', '.', cwd=self.origin)
        run('git', *WHO, 'commit', '-qm', text, cwd=self.origin)
        return run('git', 'rev-parse', 'HEAD', cwd=self.origin)

    def tag(self, name, key=None, signed=True):
        sign = ['-c', 'gpg.format=ssh', '-c', f'user.signingkey={key or self.key}'] if signed else []
        run('git', *WHO, *sign, 'tag', '-s' if signed else '-a', '-m', name, name, cwd=self.origin)

    def test_a_signed_release_verifies_and_others_are_refused(self):
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        self.tag('release-20261021-1300', key=self.other)
        self.tag('release-20261021-1400', signed=False)
        run('git', 'fetch', '-q', '--tags', 'origin', cwd=self.app)
        self.assertEqual(release.verify('release-20261021-1200'), ('release-20261021-1200', sha))
        for tag, why in (('release-20261021-1300', 'not signed with the release key'), ('release-20261021-1400', 'not signed')):
            with self.assertRaisesRegex(release.Refused, why):
                release.verify(tag)

    def test_a_computer_without_ssh_keygen_is_told_what_to_install(self):
        self.tag('release-20261021-1200')
        raw = subprocess.run(['git', 'cat-file', 'tag', 'release-20261021-1200'], cwd=self.origin, capture_output=True).stdout
        with mock.patch.object(release.subprocess, 'run', side_effect=FileNotFoundError('ssh-keygen')), \
                self.assertRaisesRegex(release.CannotCheck, 'apt install openssh-client'):
            release.signed_commit(raw, 'release-20261021-1200', self.signers)

    def test_a_signed_tag_under_another_name_is_refused(self):
        self.tag('release-20261021-1200')
        raw = subprocess.run(['git', 'cat-file', 'tag', 'release-20261021-1200'], cwd=self.origin, capture_output=True).stdout
        release.signed_commit(raw, 'release-20261021-1200', self.signers)
        with self.assertRaisesRegex(release.Refused, 'does not name itself'):
            release.signed_commit(raw, 'release-20261022-1200', self.signers)  # an old release replayed as a new one
        with self.assertRaisesRegex(release.Refused, 'not signed with'):
            release.signed_commit(raw.replace(b'\n\nrelease', b'\n\nchanged'),
                                  'release-20261021-1200', self.signers)

    def test_minimum_moves_the_install_script_on_to_the_newest_signed_release_and_never_back(self):
        script = self.app / 'scripts' / 'get-machine.sh'
        script.parent.mkdir()
        windows = self.app / 'install.ps1'  # carries the same script
        for path in (script, windows):
            path.write_text("a\nMINIMUM='release-20261020-1200'\nb\n")
        self.tag('release-20261021-1200')
        run('git', 'fetch', '-q', '--tags', 'origin', cwd=self.app)
        release.main(['minimum'])
        for path in (script, windows):
            self.assertEqual(path.read_text(), "a\nMINIMUM='release-20261021-1200'\nb\n")
        self.tag('release-20261021-1300', key=self.other)
        run('git', 'fetch', '-q', '--tags', 'origin', cwd=self.app)
        with self.assertRaises(SystemExit):
            release.main(['minimum'])
        run('git', 'tag', '-d', 'release-20261021-1300', cwd=self.app)
        script.write_text("MINIMUM='release-20261022-1200'\n")
        release.main(['minimum'])
        self.assertEqual(script.read_text(), "MINIMUM='release-20261022-1200'\n")

    def test_update_takes_the_newest_signed_release_and_never_an_unsigned_one(self):
        good = self.commit('two')
        self.tag('release-20261021-1200')
        self.commit('three, unsigned')
        self.tag('release-20261021-1300', signed=False)
        with self.assertRaises(SystemExit) as refused:
            release.main(['update'])
        self.assertIn('Unsigned update refused', str(refused.exception))
        self.assertNotEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), good)
        release.main(['update', '--tag', 'release-20261021-1200'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), good)

    def test_each_update_notes_how_it_went_for_the_service(self):
        state = lambda: json.loads((self.app / '.git' / release.STATE).read_text())
        self.commit('two')
        self.tag('release-20261021-1200')
        self.commit('three, unsigned')
        self.tag('release-20261021-1300', signed=False)
        with self.assertRaises(SystemExit):
            release.main(['update'])
        self.assertEqual((state()['outcome'], state()['step'], state()['current_at']), ('failed', 'verify', None))
        release.main(['update', '--tag', 'release-20261021-1200'])
        self.assertEqual((state()['outcome'], state()['install_pending'], state()['current_at']), ('moved', True, None))
        self.installer('exit 0')
        with mock.patch.object(release, 'busy', return_value=False):
            release.main(['update', '--install', '--tag', 'release-20261021-1200'])  # moved, never installed: in full
        self.assertEqual(self.installs(), [''])
        self.assertEqual((state()['outcome'], state()['install_pending']), ('current', False))
        current = state()['current_at']
        self.assertTrue(current)
        with mock.patch.object(release, 'busy', return_value=True):
            self.commit('four')
            self.tag('release-20261021-1400')
            release.main(['update', '--install'])
        self.assertEqual((state()['outcome'], state()['current_at']), ('busy', current))  # waits: still current as of then
        self.installer('exit 3')
        with mock.patch.object(release, 'busy', return_value=False):
            with self.assertRaisesRegex(SystemExit, 'exit 3'):
                release.main(['update', '--install'])
        self.assertEqual((state()['outcome'], state()['step'], state()['current_at']), ('failed', 'install', current))
        self.assertTrue(state()['install_pending'])
        run('git', 'remote', 'set-url', 'origin', str(self.tmp / 'gone'), cwd=self.app)
        with self.assertRaises(SystemExit):
            release.main(['update'])
        self.assertEqual(state()['step'], 'fetch')

    def installer(self, end):
        """An ./install.sh in the checkout that logs its arguments, then ends with `end`."""
        log = self.app / '.git' / 'installs.log'
        log.unlink(missing_ok=True)
        (self.app / 'install.sh').write_text(f'#!/bin/sh\necho "$3" >> "{log}"\n{end}\n')
        (self.app / 'install.sh').chmod(0o755)

    def installs(self):
        log = self.app / '.git' / 'installs.log'
        return log.read_text().splitlines() if log.exists() else []

    def test_a_release_whose_install_failed_is_installed_in_full_until_it_goes_through(self):
        state = lambda: json.loads((self.app / '.git' / release.STATE).read_text())
        self.commit('two')
        self.tag('release-20261021-1200')
        self.installer('exit 3')
        with mock.patch.object(release, 'busy', return_value=False):
            with self.assertRaises(SystemExit):
                release.main(['update', '--install'])  # git moved, the install failed
            self.assertEqual((state()['outcome'], state()['step'], state()['install_pending']), ('failed', 'install', True))
            with self.assertRaises(SystemExit):
                release.main(['update', '--install'])  # already on it: the whole install again, not only a waiting bridge
            self.assertEqual(self.installs(), ['', ''])
            self.assertEqual((state()['outcome'], state()['current_at']), ('failed', None))
            with mock.patch.object(release, 'busy', return_value=True):
                release.main(['update', '--install'])  # work running: still not current
            self.assertEqual((state()['outcome'], state()['install_pending'], state()['current_at']), ('busy', True, None))
            self.installer('exit 0')
            release.main(['update', '--install'])
            self.assertEqual(self.installs(), [''])
            self.assertEqual((state()['outcome'], state()['install_pending']), ('current', False))
            release.main(['update', '--install'])  # installed: from now on only a waiting bridge
            self.assertEqual(self.installs(), ['', '--if-bridge-waits'])

    def test_an_install_whose_version_never_started_goes_back_to_the_one_that_runs(self):
        state = lambda: json.loads((self.app / '.git' / release.STATE).read_text())
        head = lambda: run('git', 'rev-parse', 'HEAD', cwd=self.app)
        before, new = head(), self.commit('two')
        self.tag('release-20261021-1200')
        with mock.patch.object(release, 'busy', return_value=False):
            for code, part in ((20, 'deps'), (21, 'openclaw'), (22, 'config'), (23, 'bridge'), (24, 'service')):
                self.installer(f'exit {code}')
                with self.assertRaisesRegex(SystemExit, f'{part}.* the next run tries again'):
                    release.main(['update', '--install'])
                self.assertEqual(self.installs(), [''])  # each night in full
                self.assertEqual((head(), (self.app / 'app.py').read_text()), (before, 'one'))
                self.assertEqual((state()['step'], state()['part'], state()['install_pending']), ('install', part, False))
            self.installer('exit 25')  # the new version runs, only slowly: it stays, and is installed again in full
            with self.assertRaises(SystemExit):
                release.main(['update', '--install'])
            self.assertEqual((head(), state()['part'], state()['install_pending']), (new, 'health', True))
            self.installer('exit 0')
            release.main(['update', '--install'])
        self.assertEqual((head(), state()['outcome'], state()['install_pending']), (new, 'current', False))
        self.assertNotIn('part', state())

    def test_going_back_keeps_the_owners_changes_and_never_undoes_what_was_set_aside(self):
        (self.app / 'app.py').write_text('changed here')
        before = run('git', 'rev-parse', 'HEAD', cwd=self.app)
        (self.origin / 'other.py').write_text('new')
        self.commit('one')  # the release adds a file, app.py stays as it was
        self.tag('release-20261021-1200')
        self.installer('exit 22')
        with mock.patch.object(release, 'busy', return_value=False), self.assertRaises(SystemExit):
            release.main(['update', '--install'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), before)
        self.assertEqual((self.app / 'app.py').read_text(), 'changed here')
        new = self.commit('two')  # and now one that the change does not fit on
        self.tag('release-20261021-1300')
        with mock.patch.object(release, 'busy', return_value=False), self.assertRaises(SystemExit):
            release.main(['update', '--install'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), new)
        self.assertTrue(json.loads((self.app / '.git' / release.STATE).read_text())['install_pending'])

    def test_a_first_install_starts_from_the_newest_signed_release_not_main(self):
        good = self.commit('two')
        self.tag('release-20261021-1200')
        self.commit('three, on main only')
        run('git', 'pull', '-q', '--ff-only', cwd=self.app)  # a fresh clone: main, ahead of the release
        self.assertEqual(release.first_install(), ('release-20261021-1200', good))
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), good)
        self.assertEqual((self.app / 'app.py').read_text(), 'two')
        self.assertIsNone(release.first_install())  # the release's own installer: already there

    def test_a_first_install_with_no_signed_release_changes_nothing(self):
        self.commit('two')
        self.tag('release-20261021-1200', key=self.other)
        run('git', 'pull', '-q', '--ff-only', cwd=self.app)
        before = run('git', 'rev-parse', 'HEAD', cwd=self.app)
        with self.assertRaisesRegex(release.Refused, 'not signed with the release key'):
            release.first_install()
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), before)

    def own_commit(self, name, text):
        (self.app / name).write_text(text)
        run('git', 'add', name, cwd=self.app)
        run('git', *WHO, 'commit', '-qm', 'own: ' + name, cwd=self.app)

    def test_update_replays_the_machines_own_commits_on_the_release(self):
        self.own_commit('fix.py', 'a merged self-fix')
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD^', cwd=self.app), sha)
        self.assertEqual((self.app / 'fix.py').read_text(), 'a merged self-fix')
        self.assertEqual((self.app / 'app.py').read_text(), 'two')
        release.main(['update'])  # nothing new: stays
        self.assertEqual(run('git', 'rev-parse', 'HEAD^', cwd=self.app), sha)

    def parked(self):
        out = run('git', 'for-each-ref', '--format=%(refname) %(objectname)', release.PARKED, cwd=self.app)
        return [line.split() for line in out.splitlines()]

    def test_own_commits_that_do_not_apply_are_set_aside_and_the_update_goes_on(self):
        self.own_commit('app.py', 'mine')
        own = run('git', 'rev-parse', 'HEAD', cwd=self.app)
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        with mock.patch('builtins.print') as said:
            release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), sha)  # never stuck on the old version
        self.assertEqual((self.app / 'app.py').read_text(), 'two')
        self.assertEqual(run('git', 'status', '--porcelain', '--untracked-files=no', cwd=self.app), '')
        self.assertEqual(self.parked(), [[release.PARKED + own, own]])  # kept, to come back as a to-do
        self.assertIn('set aside', said.call_args[0][0])
        release.main(['update'])  # nothing new: stays, nothing more set aside
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), sha)
        self.assertEqual(len(self.parked()), 1)

    def test_uncommitted_changes_in_the_way_are_set_aside(self):
        (self.app / 'app.py').write_text('edited here')
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), sha)
        self.assertEqual((self.app / 'app.py').read_text(), 'two')
        [(name, kept)] = self.parked()
        self.assertEqual(run('git', 'show', f'{kept}:app.py', cwd=self.app), 'edited here')

    def test_changes_out_of_the_way_stay_and_own_commits_still_replay(self):
        self.own_commit('fix.py', 'a merged self-fix')
        (self.app / 'app.py').write_text('edited here')  # in the way of the release
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD^', cwd=self.app), sha)  # the fix applies, so it stays
        self.assertEqual((self.app / 'fix.py').read_text(), 'a merged self-fix')
        self.assertEqual(len(self.parked()), 1)  # only the changes went aside
        # changes nothing touches are kept in place, as before
        (self.app / 'fix.py').write_text('still editing')
        self.commit('three')
        self.tag('release-20261021-1300')
        release.main(['update'])
        self.assertEqual((self.app / 'fix.py').read_text(), 'still editing')
        self.assertEqual(len(self.parked()), 1)

    def own_sha(self, name, text):
        self.own_commit(name, text)
        return run('git', 'rev-parse', 'HEAD', cwd=self.app)

    def test_only_the_own_commits_that_do_not_apply_are_set_aside(self):
        first = self.own_sha('fix.py', 'applies')
        clash = self.own_sha('app.py', 'mine')
        last = self.own_sha('z.py', 'applies too')
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD~2', cwd=self.app), sha)  # the two that apply, on the release
        self.assertEqual(run('git', 'log', '--format=%s', '-2', cwd=self.app).split('\n'), ['own: z.py', 'own: fix.py'])
        self.assertEqual((self.app / 'app.py').read_text(), 'two')
        self.assertEqual(self.parked(), [[release.PARKED + clash, clash]])
        self.assertNotIn(first, run('git', 'rev-list', 'HEAD', cwd=self.app))  # replayed as new commits, refs dropped
        self.assertNotIn(last, run('git', 'rev-list', 'HEAD', cwd=self.app))

    def test_a_rerun_after_a_run_cut_off_mid_rebase_loses_no_commit(self):
        first = self.own_sha('fix.py', 'applies')
        clash = self.own_sha('app.py', 'mine')
        last = self.own_sha('z.py', 'applies too')
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        run('git', 'fetch', '-q', '--tags', 'origin', cwd=self.app)
        subprocess.run(['git', *WHO, 'rebase', '-q', '--onto', sha, first + '^'], cwd=self.app, capture_output=True)
        self.assertTrue((self.app / '.git' / 'rebase-merge').exists())  # stopped on the clash, as a killed run leaves it
        release.main(['update'])
        self.assertFalse((self.app / '.git' / 'rebase-merge').exists())
        self.assertEqual(run('git', 'rev-parse', 'HEAD~2', cwd=self.app), sha)
        self.assertTrue((self.app / 'fix.py').exists() and (self.app / 'z.py').exists())
        self.assertEqual(self.parked(), [[release.PARKED + clash, clash]])  # a full sha: no "needs merge" ref
        release.main(['update'])  # and the next update still works
        self.assertEqual(run('git', 'rev-parse', 'HEAD~2', cwd=self.app), sha)

    def test_an_update_goes_in_after_a_power_cut_while_git_moved_the_checkout(self):
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        lock = self.app / '.git/index.lock'
        lock.write_text('')
        (self.app / 'app.py').write_text('two')  # the release's own file, already there
        with self.assertRaises(SystemExit):
            release.main(['update'])  # just made: another git may be at work
        self.assertTrue(lock.exists())
        os.utime(lock, (1, 1))
        release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), sha)
        self.assertFalse(lock.exists())

    def test_a_power_cut_around_the_move_still_leaves_the_install_due(self):
        state = lambda: json.loads((self.app / '.git' / release.STATE).read_text())
        self.commit('two')
        self.tag('release-20261021-1200')
        self.installer('exit 0')
        real = release.move_to
        for cut in ('before', 'after'):
            def move(sha, cut=cut):
                if cut == 'after':
                    real(sha)
                raise KeyboardInterrupt
            # a power cut writes nothing more, so neither does this one
            with self.subTest(cut), mock.patch.object(release, 'busy', return_value=False), mock.patch.object(release, 'move_to', move):
                noted = release.note_update
                with mock.patch.object(release, 'note_update', lambda outcome, *a, **k: outcome != 'failed' and noted(outcome, *a, **k)), \
                        self.assertRaises(KeyboardInterrupt):
                    release.main(['update', '--install'])
                self.assertEqual((state()['outcome'], state()['install_pending'], self.installs()), ('moving', True, []))
        with mock.patch.object(release, 'busy', return_value=False):
            release.main(['update', '--install'])
        self.assertEqual((state()['outcome'], state()['install_pending'], self.installs()), ('current', False, ['']))

    def test_a_full_disk_changes_nothing(self):
        before = run('git', 'rev-parse', 'HEAD', cwd=self.app)
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        full = types.SimpleNamespace(free=100_000_000)
        with mock.patch.object(release.shutil, 'disk_usage', lambda place: full), self.assertRaisesRegex(SystemExit, 'MB free'):
            release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), before)
        self.assertEqual(release.read_update()['step'], 'disk')
        release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), sha)

    def test_a_run_cut_off_after_the_checkout_moved_keeps_the_own_commits(self):
        own = self.own_sha('fix.py', 'a merged self-fix')
        (self.app / 'app.py').write_text('edited here')
        self.commit('two')
        self.tag('release-20261021-1200')
        real = release.git

        def cut_off(*args, **kwargs):
            if 'cherry-pick' in args:
                raise KeyboardInterrupt('the service stopped')
            return real(*args, **kwargs)
        with mock.patch.object(release, 'git', cut_off), self.assertRaises(KeyboardInterrupt):
            release.main(['update'])
        kept = dict(self.parked())
        self.assertEqual(kept.pop(release.PARKED + own), own)  # the own commit and the changes both kept
        [changes] = kept.values()
        self.assertEqual(run('git', 'show', f'{changes}:app.py', cwd=self.app), 'edited here')

    def release_adds(self, files):
        for name, text in files.items():
            (self.origin / name).parent.mkdir(parents=True, exist_ok=True)
            (self.origin / name).write_text(text)
        run('git', 'add', '-f', '.', cwd=self.origin)
        run('git', *WHO, 'commit', '-qm', 'adds ' + ', '.join(files), cwd=self.origin)
        self.tag('release-20261021-1200')
        return run('git', 'rev-parse', 'HEAD', cwd=self.origin)

    def backup(self, name):
        return f'{name}.local-{release.dt.date.today():%Y%m%d}'

    def test_a_file_added_here_where_the_release_adds_one_is_kept_aside_and_the_update_goes_on(self):
        for ignored in (False, True):  # git refused to move over one; an ignored one it overwrote without a word
            with self.subTest(ignored=ignored):
                if ignored:
                    self.setUp()  # a fresh Machine
                    (self.app / '.git' / 'info' / 'exclude').write_text('notes.md\n')
                (self.app / 'notes.md').write_text('the owner\'s own notes')
                sha = self.release_adds({'notes.md': 'from the release'})
                with mock.patch('builtins.print') as said:
                    release.main(['update'])
                self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), sha)  # never stuck on the old version
                self.assertEqual((self.app / 'notes.md').read_text(), 'from the release')
                self.assertEqual((self.app / self.backup('notes.md')).read_text(), 'the owner\'s own notes')
                self.assertIn(f'notes.md is now {self.backup("notes.md")}', said.call_args[0][0])  # told once
                [line] = (self.app / '.git' / release.KEPT).read_text().splitlines()
                self.assertEqual(line.split('\t')[1:], [sha, 'notes.md', self.backup('notes.md')])
                with mock.patch('builtins.print') as said:
                    release.main(['update'])  # nothing new: nothing more moved, nothing said about it
                self.assertNotIn('is now', said.call_args[0][0])
                self.assertEqual(len((self.app / '.git' / release.KEPT).read_text().splitlines()), 1)

    def test_a_file_where_the_release_adds_a_folder_and_a_second_backup_on_the_same_day(self):
        (self.app / 'notes').write_text('a file of the owner\'s')
        (self.app / self.backup('notes')).write_text('an earlier backup')
        (self.app / 'tools').mkdir()
        (self.app / 'tools' / 'mine.sh').write_text('stays')  # a folder of the owner's beside the release's files
        self.own_commit('fix.py', 'a merged self-fix')
        (self.app / 'app.py').write_text('edited here')  # a changed tracked file that fits: kept in place
        sha = self.release_adds({'notes/one.md': 'release', 'tools/run.sh': 'release'})
        release.main(['update'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD^', cwd=self.app), sha)
        self.assertEqual((self.app / 'notes' / 'one.md').read_text(), 'release')
        self.assertEqual((self.app / self.backup('notes')).read_text(), 'an earlier backup')
        self.assertEqual((self.app / (self.backup('notes') + '-2')).read_text(), 'a file of the owner\'s')
        self.assertEqual((self.app / 'tools' / 'mine.sh').read_text(), 'stays')
        self.assertEqual((self.app / 'app.py').read_text(), 'edited here')
        self.assertEqual((self.app / 'fix.py').read_text(), 'a merged self-fix')
        self.assertEqual(self.parked(), [])

    def test_a_file_kept_aside_goes_back_when_the_checkout_does_not_move(self):
        (self.app / 'notes.md').write_text('the owner\'s own notes')
        self.release_adds({'notes.md': 'from the release'})
        stuck = subprocess.CompletedProcess([], 1, '', 'could not move')
        with mock.patch.object(release, 'moved_to', return_value=stuck), self.assertRaisesRegex(SystemExit, 'nothing changed'):
            release.main(['update'])
        self.assertEqual((self.app / 'notes.md').read_text(), 'the owner\'s own notes')
        self.assertFalse((self.app / self.backup('notes.md')).exists())

    def test_the_service_reads_the_same_folder(self):
        from machine.setup import parked_fixes
        self.assertEqual(parked_fixes.PARKED, release.PARKED)

    def test_install_waits_while_something_runs_and_then_installs(self):
        sha = self.commit('two')
        self.tag('release-20261021-1200')
        installs = []
        real = subprocess.run
        def fake(args, **kwargs):
            if str(args[0]).endswith('install.sh'):
                installs.append(args[1:])
                return subprocess.CompletedProcess(args, 0)
            return real(args, **kwargs)
        with mock.patch.object(release, 'busy', return_value=True), mock.patch.object(release.subprocess, 'run', fake):
            release.main(['update', '--install'])
        self.assertNotEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), sha)
        self.assertEqual(installs, [])
        with mock.patch.object(release, 'busy', return_value=False), mock.patch.object(release.subprocess, 'run', fake):
            release.main(['update', '--install'])
        self.assertEqual(run('git', 'rev-parse', 'HEAD', cwd=self.app), sha)
        # unattended: a changed bridge waits for a quiet night and a Gateway restart, never a failed unit (staged_swap)
        self.assertEqual(installs, [['--non-interactive', '--unattended']])
        # A night with no new release: only a bridge that still waits for OpenClaw's memory index goes in (the
        # installer does nothing when none does), and only when nothing runs.
        with mock.patch.object(release, 'busy', return_value=True), mock.patch.object(release.subprocess, 'run', fake):
            release.main(['update', '--install'])
        self.assertEqual(len(installs), 1)
        with mock.patch.object(release, 'busy', return_value=False), mock.patch.object(release.subprocess, 'run', fake):
            release.main(['update', '--install'])
            release.main(['update'])  # by hand, without --install: never runs the installer
        self.assertEqual(installs[1:], [['--non-interactive', '--unattended', '--if-bridge-waits']])
        def failing(args, **kwargs):
            return subprocess.CompletedProcess(args, 1) if str(args[0]).endswith('install.sh') else real(args, **kwargs)
        with mock.patch.object(release, 'busy', return_value=False), mock.patch.object(release.subprocess, 'run', failing), \
                self.assertRaisesRegex(SystemExit, 'still not in OpenClaw'):
            release.main(['update', '--install'])

    def open_setup(self):
        """./install.sh asking its questions in another process."""
        setup = subprocess.Popen([sys.executable, '-c', 'import sys; from machine.setup import open_setup\n'
                                  'with open_setup.held(sys.argv[1]): print("open", flush=True); sys.stdin.read()', str(self.app)],
                                 cwd=HERE, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        self.addCleanup(setup.communicate)
        self.addCleanup(setup.kill)
        self.assertEqual(setup.stdout.readline(), 'open\n')
        return setup

    def test_the_nightly_update_gives_an_open_setup_one_night(self):
        installs, real = [], subprocess.run

        def fake(args, **kwargs):
            if str(args[0]).endswith('install.sh'):
                installs.append(args[1:])
                return subprocess.CompletedProcess(args, 0)
            return real(args, **kwargs)

        def night(*more, terminal=False):
            with mock.patch.object(release, 'busy', return_value=False), mock.patch.object(release.subprocess, 'run', fake), \
                    mock.patch.object(release.sys, 'stdin', mock.Mock(isatty=lambda: terminal)), contextlib.redirect_stdout(io.StringIO()) as said:
                release.main(['update', *(more or ['--install'])])
            return run('git', 'rev-parse', 'HEAD', cwd=self.app), said.getvalue()
        two = self.commit('two')
        self.tag('release-20261021-1200')
        first = self.open_setup()
        at, said = night()
        self.assertNotEqual(at, two)
        self.assertIn('a setup (./install.sh) is open in a terminal: trying again next time', said)
        self.assertEqual((installs, release.read_update()['outcome']), ([], 'busy'))
        self.assertEqual(night()[0], two)  # left open for days: the next night it goes in
        self.assertEqual(len(installs), 1)
        three = self.commit('three')
        self.tag('release-20261022-1200')
        self.assertEqual(night()[0], three)  # and every night after
        first.kill()
        first.wait()
        four = self.commit('four')
        self.tag('release-20261023-1200')
        self.assertTrue((self.app / '.git/machine-setup-open').exists())  # what a killed setup leaves holds nothing up
        self.assertEqual(night()[0], four)
        five = self.commit('five')
        self.tag('release-20261024-1200')
        self.open_setup()  # another setup gets its own night, not an update someone starts by hand
        self.assertEqual(night()[0], four)
        at, said = night(terminal=True)
        self.assertEqual(at, five)
        self.assertIn('A setup (./install.sh) is open in a terminal. The update goes on', said)
        six = self.commit('six')
        self.tag('release-20261025-1200')
        at, said = night('--tag', 'release-20261025-1200')
        self.assertEqual(at, six)
        self.assertIn('The update goes on', said)

    def test_cut_signs_origin_main_with_the_key_and_verifies_it(self):
        sha = self.commit('two')
        release.main(['cut', '--key', str(self.key), '--no-push'])
        self.gate.assert_called_once_with('TheMachine', sha, cwd=self.app)
        tags = release.releases()
        self.assertEqual(len(tags), 1)
        self.assertEqual(release.verify(tags[0])[1], sha)
        release.main(['cut', '--key', str(self.key), '--no-push'])  # nothing new on main: no second tag
        self.assertEqual(release.releases(), tags)
        self.gate.assert_called_once()

    def test_a_release_builds_the_desktop_app_only_when_it_or_the_skill_changed(self):
        self.tag('release-20261021-1200')
        (self.origin / 'desktop').mkdir()
        (self.origin / 'desktop' / 'main.rs').write_text('fn main() {}')
        self.commit('the desktop app changes')
        self.tag('release-20261022-1200')
        self.commit('only the Machine changes')
        self.tag('release-20261023-1200')
        run('git', 'fetch', '-q', '--tags', 'origin', cwd=self.app)
        real, latest, calls = subprocess.run, ['release-20261021-1200'], []

        def gh(args, **kwargs):
            if args[0] != 'gh':
                return real(args, **kwargs)
            calls.append(args[1:3])
            return subprocess.CompletedProcess(args, 0, latest[0] + '\n' if args[1] == 'release' else '', '')
        with mock.patch.object(release.subprocess, 'run', side_effect=gh):
            release.desktop_release('release-20261022-1200')
            self.assertIn(['workflow', 'run'], calls)
            calls.clear()
            latest[0] = 'release-20261022-1200'
            release.desktop_release('release-20261023-1200')
            self.assertEqual(calls, [['release', 'view']])
            latest[0] = ''  # none published yet
            release.desktop_release('release-20261023-1200')
            self.assertIn(['workflow', 'run'], calls)
        # the skill's zips go on the same release: a change to it builds one too
        (self.origin / 'claude-plugin').mkdir()
        (self.origin / 'claude-plugin' / 'SKILL.md').write_text('---\nname: the-machine\n---\n')
        self.commit('only the skill changes')
        self.tag('release-20261024-1200')
        run('git', 'fetch', '-q', '--tags', 'origin', cwd=self.app)
        latest[0], calls[:] = 'release-20261023-1200', []
        with mock.patch.object(release.subprocess, 'run', side_effect=gh):
            release.desktop_release('release-20261024-1200')
        self.assertIn(['workflow', 'run'], calls)
        # and so do the browser extension's (its zip to load by hand)
        (self.origin / 'extension').mkdir()
        (self.origin / 'extension' / 'manifest.json').write_text('{"version": "0.1.0"}')
        self.commit('only the browser extension changes')
        self.tag('release-20261025-1200')
        run('git', 'fetch', '-q', '--tags', 'origin', cwd=self.app)
        latest[0], calls[:] = 'release-20261024-1200', []
        with mock.patch.object(release.subprocess, 'run', side_effect=gh):
            release.desktop_release('release-20261025-1200')
        self.assertIn(['workflow', 'run'], calls)

    def test_cut_refuses_a_commit_with_translations_missing(self):
        # the commit's own translator decides, run on its own files: here one that finds a help article missing
        (self.origin / 'scripts').mkdir()
        (self.origin / 'scripts' / 'translate.py').write_text(
            "import sys\nprint('nl: docs/help/gmail.md not translated')\nsys.exit(1)  # '--list'\n")
        sha = self.commit('two')
        with self.assertRaisesRegex(SystemExit, 'not every language is translated yet(.|\n)*nl: docs/help/gmail.md not translated'):
            release.main(['cut', '--key', str(self.key), '--no-push'])
        self.assertEqual(release.releases(), [])
        self.green.assert_not_called()
        self.assertEqual(run('git', 'worktree', 'list', '--porcelain', cwd=self.app).count('worktree '), 1, 'the worktree is gone')
        (self.origin / 'scripts' / 'translate.py').write_text('import sys\nsys.exit(0)\n')
        sha = self.commit('three')
        release.main(['cut', '--key', str(self.key), '--no-push'])
        self.assertEqual(release.verify(release.releases()[-1])[1], sha)

    def test_cut_checks_a_translator_from_before_list(self):
        # an older commit's translator knows only --check: its nonzero counts refuse, not its usage error
        (self.origin / 'scripts').mkdir()
        (self.origin / 'scripts' / 'translate.py').write_text(
            "import sys\nassert sys.argv[1:] == ['all', '--check'], sys.argv\n"
            "print('nl: 0 catalog keys to translate, 0 no longer in en.json')\n"
            "print('fr: 2 help articles to translate, 0 out of date')\nsys.exit(1)\n")
        self.commit('two')
        with self.assertRaises(SystemExit) as refused:
            release.main(['cut', '--key', str(self.key), '--no-push'])
        self.assertIn('fr: 2 help articles to translate', str(refused.exception))
        self.assertNotIn('nl: 0', str(refused.exception))
        self.assertEqual(release.releases(), [])

    def test_failed_scan_never_creates_or_pushes_a_release(self):
        self.commit('two')
        self.gate.side_effect = RuntimeError('scan did not pass')
        with self.assertRaisesRegex(SystemExit, 'Not released: scan did not pass'):
            release.main(['cut', '--key', str(self.key)])
        self.assertEqual(release.releases(), [])
        self.assertEqual(run('git', 'tag', '--list', cwd=self.origin), '')

    def test_cut_needs_a_passed_full_test_run_on_the_commit(self):
        sha = self.commit('two')
        self.green.side_effect = RuntimeError(f'no full test run passed on {sha[:7]}')
        with self.assertRaisesRegex(SystemExit, f'Not released: no full test run passed on {sha[:7]}'):
            release.main(['cut', '--key', str(self.key)])
        self.green.assert_called_once_with(sha)
        self.assertEqual(release.releases(), [])
        self.gate.assert_not_called()

    def test_full_run_runs_every_test_on_the_commit_and_cuts_when_it_passes(self):
        sha = self.commit('two')
        self.green.side_effect = RuntimeError(f'no full test run passed on {sha[:7]}')
        with mock.patch.object(release, 'full_run') as started:
            release.main(['cut', '--key', str(self.key), '--no-push', '--full-run'])
        started.assert_called_once_with(sha)
        self.assertEqual(len(release.releases()), 1)
        self.gate.assert_called_once()
        run('git', 'tag', '-d', release.releases()[0], cwd=self.app)  # the next cut may fall in the same minute
        with mock.patch.object(release, 'full_run', side_effect=RuntimeError(f'the full test run on {sha[:7]} failure')):
            with self.assertRaisesRegex(SystemExit, 'Not released: the full test run on .* failure'):
                release.main(['cut', '--key', str(self.key), '--no-push', '--full-run'])
        self.assertEqual(release.releases(), [])

    def test_full_run_waits_for_a_full_run_going_on_the_commit_and_cuts_when_it_passes(self):
        sha = self.commit('two')
        going = {'id': 7, 'head_sha': sha, 'html_url': 'https://example.invalid/run'}
        self.green.side_effect = [release.Going(f'the full test run on {sha[:7]} is not done yet', going), None]
        with mock.patch.object(release, 'full_run') as started, mock.patch.object(release, 'wait_for') as waited:
            release.main(['cut', '--key', str(self.key), '--no-push', '--full-run'])
        waited.assert_called_once_with(going)
        started.assert_not_called()  # no second run
        self.assertEqual(self.green.call_count, 2)
        self.assertEqual(len(release.releases()), 1)
        run('git', 'tag', '-d', release.releases()[0], cwd=self.app)
        # it failed: nothing is cut
        self.green.side_effect = [release.Going('not done yet', going), RuntimeError(f'the full test run on {sha[:7]} failure')]
        with mock.patch.object(release, 'full_run'), mock.patch.object(release, 'wait_for'):
            with self.assertRaisesRegex(SystemExit, 'Not released: the full test run on .* failure'):
                release.main(['cut', '--key', str(self.key), '--no-push', '--full-run'])
        self.assertEqual(release.releases(), [])
        # without --full-run it says so and cuts nothing
        self.green.side_effect = release.Going('the full test run is not done yet', going)
        with mock.patch.object(release, 'wait_for') as waited:
            with self.assertRaisesRegex(SystemExit, 'not done yet'):
                release.main(['cut', '--key', str(self.key), '--no-push'])
        waited.assert_not_called()

    def test_waiting_for_a_run_polls_until_it_is_done(self):
        states = iter([{'status': 'in_progress'}, {'total_count': 3}, {'status': 'completed'}])
        with mock.patch.object(release, '_gh_api', side_effect=lambda path: next(states)), mock.patch.object(release.time, 'sleep'):
            release.wait_for({'id': 7, 'head_sha': 'a' * 40, 'html_url': 'https://example.invalid/run'})
        with mock.patch.object(release, '_gh_api', return_value={'status': 'in_progress', 'total_count': 3}), \
                mock.patch.object(release.time, 'sleep'):
            with self.assertRaisesRegex(RuntimeError, 'did not finish'):
                release.wait_for({'id': 7, 'head_sha': 'a' * 40, 'html_url': 'https://example.invalid/run'}, limit=0)

    def test_a_run_github_holds_without_jobs_is_waited_for_longer_and_says_why(self):
        clock = FakeClock()
        run = {'id': 7, 'head_sha': 'a' * 40, 'html_url': 'https://example.invalid/run', 'created_at': '2026-01-01T00:00:00Z'}
        clock.now = release._epoch(run['created_at'])
        jobs = {'total_count': 0}

        def api(path):
            if path.endswith('/jobs?filter=latest&per_page=1'):
                return jobs
            if clock.now - release._epoch(run['created_at']) >= 70 * 60:  # GitHub makes the jobs after 70 minutes
                jobs['total_count'] = 4
            return {'status': 'completed' if clock.now - release._epoch(run['created_at']) >= 80 * 60 else 'queued'}
        out = io.StringIO()
        with mock.patch.object(release, '_gh_api', side_effect=api), mock.patch.object(release, 'time', clock), \
                contextlib.redirect_stdout(out):
            release.wait_for(run)  # past the 45 minutes a run with jobs gets
        self.assertIn('GitHub has made no jobs for it yet', out.getvalue())
        self.assertIn('our runners are not the hold-up', out.getvalue())
        # never any jobs: it gives up after the longer limit, and says where the run is
        jobs['total_count'] = 0
        clock.now = release._epoch(run['created_at'])
        with mock.patch.object(release, '_gh_api', side_effect=lambda path: jobs if 'jobs' in path else {'status': 'queued'}), \
                mock.patch.object(release, 'time', clock), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError, 'GitHub made no jobs for the full test run on aaaaaaa in 180 minutes'):
                release.wait_for(run)
        self.assertGreaterEqual(clock.now - release._epoch(run['created_at']), release.QUEUED_LIMIT)

    def test_full_run_keeps_its_branch_until_its_run_is_done(self):
        sha = self.commit('two')
        run('git', 'fetch', '-q', 'origin', cwd=self.app)
        branch = f'full-run/{sha[:12]}'
        mine = {'id': 9, 'event': 'workflow_dispatch', 'head_branch': branch, 'head_sha': sha, 'status': 'queued',
                'created_at': '2999-01-01T00:00:00Z', 'html_url': 'https://example.invalid/run'}
        seen = []

        def waited(found, poll):
            self.assertIs(found, mine)
            seen.append(run('git', 'branch', '--list', branch, cwd=self.origin))  # still there while it waits
            mine['status'] = 'completed'
        real = subprocess.run
        no_gh = lambda args, **kw: subprocess.CompletedProcess(args, 0, '', '') if args[0] == 'gh' else real(args, **kw)
        with mock.patch.object(release, 'ci_runs', return_value=[mine]), mock.patch.object(release, 'wait_for', side_effect=waited), \
                mock.patch.object(release.subprocess, 'run', side_effect=no_gh), \
                mock.patch.object(release.time, 'sleep'), contextlib.redirect_stdout(io.StringIO()):
            release.full_run(sha, poll=0)
        self.assertTrue(seen[0])
        self.assertEqual(run('git', 'branch', '--list', branch, cwd=self.origin), '')  # gone once the run is done
        self.green.assert_called_once_with(sha)
        # a run still queued when the wait gives up: the branch stays for it
        mine['status'] = 'queued'
        with mock.patch.object(release, 'ci_runs', return_value=[mine]), \
                mock.patch.object(release, 'wait_for', side_effect=RuntimeError('GitHub made no jobs')), \
                mock.patch.object(release.subprocess, 'run', side_effect=no_gh), \
                mock.patch.object(release.time, 'sleep'), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError, 'GitHub made no jobs'):
                release.full_run(sha, poll=0)
        self.assertTrue(run('git', 'branch', '--list', branch, cwd=self.origin))

    def test_cut_an_older_tested_commit_of_main(self):
        older = self.commit('two')
        self.commit('three')
        release.main(['cut', '--key', str(self.key), '--no-push', '--commit', older])
        self.green.assert_called_once_with(older)
        self.assertEqual(release.verify(release.releases()[0])[1], older)
        run('git', *WHO, 'commit', '--allow-empty', '-qm', 'only here', cwd=self.app)
        with self.assertRaisesRegex(SystemExit, 'not on origin/main'):
            release.main(['cut', '--key', str(self.key), '--no-push', '--commit', run('git', 'rev-parse', 'HEAD', cwd=self.app)])

    def test_which_full_runs_count(self):
        sha, base = 'a' * 40, 'b' * 40
        def runs(*found):
            return mock.patch.object(release, 'ci_runs', side_effect=lambda query: list(found) if 'head_sha' in query else [])
        run_of = lambda event, status, conclusion, marker=None: {
            'id': 1, 'event': event, 'status': status, 'conclusion': conclusion, 'html_url': 'https://example.invalid/run',
            'head_sha': sha, 'marker': marker}

        def gh(full_on_base):
            # the run's artifacts name what it tested (scripts/ci_runs.py); the base's runs say whether a full one passed
            def api(path):
                if '/artifacts' in path:
                    return {'artifacts': [{'name': self.marker}] if self.marker else []}
                return {'workflow_runs': [{'id': 2, 'event': 'schedule', 'conclusion': 'success', 'head_sha': base}] if full_on_base else []}
            return mock.patch.object(release, '_gh_api', side_effect=lambda path: (
                {'artifacts': []} if '/runs/2/' in path else api(path)))
        for found, marker, full_on_base, error in (
                ([run_of('push', 'completed', 'success')], None, False, None),
                ([run_of('push', 'completed', 'success')], 'tested-full', False, None),
                # a push to main that ran only what changed since a passed full run never proves a release
                ([run_of('push', 'completed', 'success')], f'tested-since-{base}', True, 'no full test run passed'),
                ([run_of('push', 'completed', 'success')], f'tested-since-{base}', False, 'no full test run passed'),
                ([run_of('pull_request', 'completed', 'success')], None, False, 'no full test run passed'),
                ([run_of('merge_group', 'completed', 'success')], None, False, 'no full test run passed'),
                # still going: a full run is waited for; a run of only what changed (or one whose plan isn't done) isn't
                ([run_of('push', 'in_progress', None)], 'tested-full', False, 'not done yet'),
                ([run_of('workflow_dispatch', 'in_progress', None)], None, False, 'not done yet'),
                ([run_of('schedule', 'queued', None)], None, False, 'not done yet'),
                ([run_of('push', 'in_progress', None)], f'tested-since-{base}', True, 'no full test run passed'),
                ([run_of('push', 'in_progress', None)], None, False, 'no full test run passed'),
                ([run_of('push', 'completed', 'failure')], None, False, 'failure'),
                ([run_of('push', 'completed', 'cancelled')], None, False, 'no full test run passed'),
                # a manual macOS or Windows run alone (portable_only) proves nothing, passed, failed or going
                ([run_of('workflow_dispatch', 'completed', 'success')], 'tested-portable', False, 'no full test run passed'),
                ([run_of('workflow_dispatch', 'completed', 'failure')], 'tested-portable', False, 'no full test run passed'),
                ([run_of('workflow_dispatch', 'in_progress', None)], 'tested-portable', False, 'no full test run passed')):
            self.marker = marker
            with self.subTest(found=found, marker=marker, full_on_base=full_on_base), runs(*found), gh(full_on_base):
                if error is None:
                    REQUIRE_GREEN(sha)
                else:
                    with self.assertRaisesRegex(RuntimeError, error):
                        REQUIRE_GREEN(sha)

    def github(self, *runs):
        """GitHub as release.py asks it, for runs on one commit: (event, status, conclusion, marker, {job: conclusion})."""
        shown = [{'id': n, 'event': r[0], 'status': r[1], 'conclusion': r[2], 'run_attempt': r[5] if len(r) > 5 else 1, 'head_sha': 'a' * 40,
                  'head_branch': 'main', 'html_url': f'https://example.invalid/run/{n}'} for n, r in enumerate(runs)]

        def api(path):
            number = int(re.search(r'/runs/(\d+)/', path)[1])
            if '/artifacts' in path:
                return {'artifacts': [{'name': runs[number][3]}] if runs[number][3] else []}
            return {'jobs': [{'name': name, 'conclusion': conclusion, 'html_url': f'https://example.invalid/job/{number}'}
                             for name, conclusion in runs[number][4].items()]}
        return mock.patch.multiple(release, ci_runs=lambda query: shown if 'head_sha' in query else [], _gh_api=api)

    SHARD, CLOSING = 'tests (3.12, 24.22.1, 2026.11.33, shard 1)', 'tests (3.12, 24.22.1, 2026.11.2)'

    def test_a_red_job_stops_the_release_whatever_passed_elsewhere(self):
        green = ('workflow_dispatch', 'completed', 'success', 'tested-full', {})
        red = {'plan': 'success', self.CLOSING: 'failure', self.SHARD: 'failure'}
        for other in (('push', 'completed', 'failure', 'tested-full', red),
                      ('push', 'completed', 'failure', f'tested-since-{"b" * 40}', red),  # it tested less, and failed
                      ('push', 'in_progress', None, 'tested-full', {self.SHARD: 'failure', 'plan': 'success'}),  # red already
                      ('push', 'completed', 'cancelled', 'tested-full', red),  # stopped after a job failed
                      ('schedule', 'completed', 'failure', 'tested-full', {self.SHARD: 'timed_out'})):
            for runs in ((green, other), (other, green)):
                with self.subTest(other=other), self.github(*runs):
                    with self.assertRaises(release.Red) as stopped:
                        REQUIRE_GREEN('a' * 40)
                    said = str(stopped.exception)
                    self.assertIn(self.SHARD + ' failed on aaaaaaa: https://example.invalid/job/', said)  # not the closing check
                    self.assertNotIn('\n', said)

    def test_a_red_job_that_passes_when_run_again_no_longer_stops_it(self):
        green = ('workflow_dispatch', 'completed', 'success', 'tested-full', {})
        with self.github(green, ('push', 'in_progress', None, 'tested-full', {self.SHARD: None}, 2)):
            with self.assertRaisesRegex(release.Going, 'started again and is not done yet'):  # not green on the other run alone
                REQUIRE_GREEN('a' * 40)
        with self.github(('push', 'completed', 'success', 'tested-full', {self.SHARD: 'success'}, 2)):
            REQUIRE_GREEN('a' * 40)
        with self.github(green, ('push', 'completed', 'failure', 'tested-full', {self.SHARD: 'failure'}, 2)):
            with self.assertRaises(release.Red):
                REQUIRE_GREEN('a' * 40)

    def test_only_jobs_a_release_runs_too_stop_it(self):
        green = ('push', 'completed', 'success', 'tested-full', {})
        for jobs in ({'portable (macos-15, shard 1)': 'failure'}, {'tests (3.14, 26, latest, shard 2)': 'failure', self.CLOSING: 'failure'}):
            with self.subTest(jobs=jobs), self.github(green, ('schedule', 'completed', 'failure', 'tested-full', jobs)):
                REQUIRE_GREEN('a' * 40)
        with self.github(green, ('schedule', 'completed', 'failure', 'tested-full', {self.CLOSING: 'failure'})):
            with self.assertRaises(release.Red):  # red with nothing else to blame
                REQUIRE_GREEN('a' * 40)

    def made_green(self, *steps):
        """make_green through these states of GitHub, one per look (the last one stays): (started a run?, waited for, seconds)."""
        clock, looks, waited = FakeClock(), [], []
        start = clock.now

        def look(sha):
            looks.append(sha)
            with self.github(*steps[min(len(looks), len(steps)) - 1]):
                return REQUIRE_GREEN(sha)
        self.green.side_effect = look
        with mock.patch.object(release, 'full_run') as started, mock.patch.object(release, 'time', clock), \
                mock.patch.object(release, 'wait_for', side_effect=lambda run: waited.append(run['id'])), \
                mock.patch.object(release, 'drop_finished_branches'), contextlib.redirect_stdout(io.StringIO()):
            release.make_green('a' * 40)
        return started.called, waited, clock.now - start

    def test_a_release_uses_mains_own_full_run(self):
        going = ('push', 'in_progress', None, 'tested-full', {})
        plan = ('push', 'in_progress', None, None, {})
        green = ('push', 'completed', 'success', 'tested-full', {})
        red = ('push', 'completed', 'failure', 'tested-full', {self.SHARD: 'failure'})
        cancelled = ('push', 'completed', 'cancelled', None, {})
        part = ('push', 'in_progress', None, f'tested-since-{"b" * 40}', {})
        self.assertEqual(self.made_green([green]), (False, [], 0))
        self.assertEqual(self.made_green([going], [green]), (False, [0], 0))
        self.assertEqual(self.made_green([plan], [plan], [going], [green]), (False, [0], 60))  # its plan says it is a full one
        self.assertEqual(self.made_green([plan], [part]), (True, [], 30))  # or that it isn't
        self.assertEqual(self.made_green([cancelled]), (True, [], 0))
        self.assertEqual(self.made_green([going], [cancelled]), (True, [0], 0))
        for steps in (([red],), ([going], [red]), ([plan], [red])):
            with self.assertRaises(release.Red):
                self.made_green(*steps)
        # red, then run again and green
        self.assertEqual(self.made_green([(*red[:1], 'in_progress', None, 'tested-full', {}, 2)], [(*green, 2)]), (False, [0], 0))

    def test_a_main_run_stuck_behind_another_is_waited_for_five_minutes(self):
        for status in ('pending', 'queued'):
            self.assertEqual(self.made_green([('push', status, None, None, {})]), (True, [], 300))
        self.assertEqual(release.PLAN_LIMIT, 300)
        with self.github(('push', 'pending', None, None, {})):  # without --full-run it says so and cuts nothing
            with self.assertRaisesRegex(release.Undecided, 'no full test run passed on aaaaaaa yet'):
                REQUIRE_GREEN('a' * 40)

    def test_cut_with_a_key_that_is_not_pinned_tags_nothing(self):
        self.commit('two')
        with self.assertRaises(SystemExit) as refused:
            release.main(['cut', '--key', str(self.other), '--no-push'])
        self.assertIn('Not released', str(refused.exception))
        self.assertEqual(release.releases(), [])


class Skill(unittest.TestCase):
    """The skill's zips each desktop release carries (scripts/skill_package.py, desktop.yml's publish), the first of which
    Settings, Apps links."""

    def test_the_zips_hold_the_skill_as_each_place_reads_it(self):
        with tempfile.TemporaryDirectory() as out:
            made = {Path(p).name: p for p in skill_package.pack(out)}
            self.assertEqual(sorted(made), sorted(skill_package.RELEASED.values()))  # the others are never on a release
            again = [Path(p).read_bytes() for p in skill_package.pack(Path(out) / 'again')]
            with zipfile.ZipFile(made[skill_package.RELEASED['claude']]) as box:  # claude.ai: one folder, its SKILL.md inside
                self.assertEqual(box.namelist(), ['the-machine/LICENSE', 'the-machine/SKILL.md'])
                self.assertEqual(box.read('the-machine/SKILL.md'), HERE.joinpath('claude-plugin/skills/the-machine/SKILL.md').read_bytes())
            with zipfile.ZipFile(made[skill_package.RELEASED['clawhub']]) as box:  # ClawHub: the folder's files at the top
                self.assertEqual(box.namelist(), ['README.md', 'SKILL.md'])
            self.assertEqual([Path(p).read_bytes() for p in made.values()], again)  # the same bytes each time
        workflow = HERE.joinpath('.github/workflows/desktop.yml').read_text(encoding='utf-8')
        self.assertIn('python3 src/scripts/skill_package.py out', workflow)
        # Settings, Apps links the zip under Or add it by address (the directory's plugin brings the skills itself)
        settings = HERE.joinpath('dashboard/settings-panels.html').read_text(encoding='utf-8')
        self.assertIn('releases/latest/download/' + skill_package.RELEASED['claude'], settings)

    def test_each_release_carries_the_browser_extension_zip(self):
        """The Chrome and Edge zip goes on each desktop release, for checking (people install it from the Chrome Web Store)."""
        workflow = HERE.joinpath('.github/workflows/desktop.yml').read_text(encoding='utf-8')
        self.assertIn('python3 src/extension/package.py extension', workflow)
        self.assertIn('extension/the-machine-browser-history-chrome-*.zip "out/the-machine-browser-extension-', workflow)
        spec = importlib.util.spec_from_file_location('extension_package', HERE / 'extension' / 'package.py')
        package = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(package)
        with tempfile.TemporaryDirectory() as out:  # exactly one Chrome zip for that glob, manifest.json at its top
            chrome = [p for p in package.build(Path(out)) if '-chrome-' in p.name]
            self.assertEqual(len(chrome), 1)
            with zipfile.ZipFile(chrome[0]) as box:
                self.assertIn('manifest.json', box.namelist())
                self.assertEqual(json.loads(box.read('manifest.json'))['name'], 'The Machine for Chrome')
            # Edge Add-ons gets the same files under its own name: only what a person reads (package.SEEN) and the tab group's name differ
            edge = [p for p in package.build(Path(out) / 'again') if '-edge-' in p.name]
            self.assertEqual(len(edge), 1)
            with zipfile.ZipFile(chrome[0]) as c, zipfile.ZipFile(edge[0]) as e:
                self.assertEqual(c.namelist(), e.namelist())
                manifest = json.loads(e.read('manifest.json'))
                self.assertEqual(manifest['name'], 'The Machine for Edge')
                self.assertNotIn('Chrome', manifest['description'])
                self.assertIn("'Your Machine is using Edge'", e.read('control.js').decode())
                self.assertNotIn('for Chrome', e.read('options.html').decode() + e.read('popup.html').decode() + e.read('consent.html').decode())
                self.assertNotIn('using Chrome', e.read('consent.html').decode())
                for name in c.namelist():
                    if name not in (*package.SEEN, 'control.js'):
                        self.assertEqual(c.read(name), e.read(name), name)
        for help_page in ('browser.md', 'tasks-extension.md'):  # where people get them: the store, never the zip
            text = HERE.joinpath('docs/help', help_page).read_text(encoding='utf-8')
            self.assertIn('https://chromewebstore.google.com/detail/', text)
            self.assertNotIn('Load unpacked', text)



class LinuxSigned(unittest.TestCase):
    """The Linux downloads people install by hand carry a signature by the key the app's updater trusts: the AppImage (which
    the updater also checks) and the .deb, which the Arch PKGBUILD installs by its checksum. Nothing else signs them."""

    def test_the_appimage_and_the_deb_are_signed_and_checked_before_publishing(self):
        workflow = HERE.joinpath('.github/workflows/desktop.yml').read_text(encoding='utf-8')
        sign = workflow[workflow.index('  updates-sign:'):workflow.index('\n  linux:\n')]
        self.assertIn('environment: mac-signing', sign)  # the update key's one place; pull requests don't get it
        self.assertIn('TAURI_SIGNING_PRIVATE_KEY: ${{ secrets.DESKTOP_UPDATER_KEY }}', sign)
        for file in ('the-machine-desktop-x86_64.AppImage', 'the-machine-desktop-amd64.deb'):
            self.assertRegex(sign, rf'for file in [^\n]*out/{file}[^\n]*; do desktop/tools/node_modules/.bin/tauri signer sign')
            self.assertRegex(sign, rf'node desktop/tools/verify.mjs [^\n]*out/{file}')
        # the very bytes the Linux job built: its checksums, passed on as outputs
        self.assertIn('echo "$DEB  out/the-machine-desktop-amd64.deb" | sha256sum -c -', sign)
        self.assertIn('echo "deb=$(sha256sum out/the-machine-desktop-amd64.deb', workflow)
        # What reaches the release is what was signed: publish takes the AppImage and the .deb only from updates-sign's
        # artifact, never the build's again (which could put other bytes beside a .sig), and checks them as they go out
        publish = workflow[workflow.index('  publish:'):]
        fetched = re.findall(r'name: (the-machine-desktop-[\w-]+)\n\s+path: (\w+)', publish)
        self.assertIn(('the-machine-desktop-updates', 'out'), fetched)
        self.assertNotIn('the-machine-desktop-linux', [name for name, _ in fetched])
        copied = ' '.join(re.findall(r'^\s*cp ([^\n]*) out/$', publish, re.M))
        for file in ('the-machine-desktop-x86_64.AppImage', 'the-machine-desktop-amd64.deb'):
            self.assertNotIn(file, copied)
            self.assertRegex(publish, rf'node src/desktop/tools/verify.mjs [^\n]*out/{file}')
        files = publish[publish.index('- name: The files'):]
        self.assertLess(files.index('verify.mjs'), files.index('sha256sum -- *'))
        self.assertIn('desktop/tools/verify.mjs\n            desktop/tauri.conf.json', publish)  # in its sparse checkout
        # pacman reads a .sig beside a package as its own (GPG) signature: the Arch package never gets one of ours
        self.assertNotIn('.pkg.tar.zst.sig', workflow)
        self.assertNotRegex(sign, r'pkg\.tar\.zst')


if __name__ == '__main__':
    unittest.main()
