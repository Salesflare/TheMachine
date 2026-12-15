"""scripts/get-machine.sh, the first thing that runs on someone's computer: it starts ./install.sh of the newest release
signed with the key in the script, and nothing from the repository before that."""
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / 'scripts' / 'get-machine.sh'
WHO = ['-c', 'user.name=t', '-c', 'user.email=t@example.invalid']
OLD, NEW, NEWER = 'release-20261021-1200', 'release-20261022-1200', 'release-20261023-1200'


def run(*args, cwd):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


class Key(unittest.TestCase):
    def test_the_key_and_address_are_the_repositorys_own(self):
        text = SCRIPT.read_text()
        self.assertEqual(re.search(r"^KEY='(.*)'$", text, re.M).group(1), (ROOT / 'deploy/release-signers').read_text().strip())
        self.assertIn("REPO='https://github.com/Salesflare/TheMachine.git'\n", text)

    def test_a_cut_off_download_runs_nothing(self):
        lines = SCRIPT.read_text().splitlines()
        self.assertEqual(lines[-1], 'main "$@"')
        with tempfile.TemporaryDirectory() as home:
            done = subprocess.run(['sh'], input='\n'.join(lines[:-1]), capture_output=True, text=True, env={'PATH': os.environ['PATH'], 'HOME': home})
            self.assertEqual((done.returncode, done.stdout, os.listdir(home)), (0, '', []))

    def test_it_never_uses_sudo(self):
        code = [line for line in SCRIPT.read_text().splitlines() if 'sudo' in line and not line.startswith('#')]
        self.assertEqual(len(code), 1)
        self.assertIn('how=', code[0])  # a command for the person


@unittest.skipIf(os.name == 'nt', 'runs in Linux, inside WSL')
class GetMachine(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.home, self.origin = self.tmp / 'home', self.tmp / 'origin'
        self.home.mkdir()
        self.origin.mkdir()
        self.key, self.other = self.tmp / 'key', self.tmp / 'other'
        for key in (self.key, self.other):
            run('ssh-keygen', '-q', '-t', 'ed25519', '-N', '', '-C', 'test', '-f', str(key), cwd=self.tmp)
        public = ' '.join(self.key.with_suffix('.pub').read_text().split()[:2])
        text = re.sub(r"^KEY='.*'$", lambda _: f"KEY='release@themachine.computer namespaces=\"git\" {public}'", SCRIPT.read_text(), flags=re.M)
        text = re.sub(r"^REPO='.*'$", lambda _: f"REPO='{self.origin}'", text, flags=re.M)
        self.script = self.tmp / 'get-machine.sh'
        self.script.write_text(text)
        self.folder = self.home / '.openclaw/workspace/tools/personal-assistant'
        run('git', 'init', '-q', '-b', 'main', cwd=self.origin)
        self.commit('old')
        self.tag(OLD)

    def commit(self, text):
        """A commit whose installer leaves a mark, so a test sees whose code ran."""
        (self.origin / 'install.sh').write_text(f'#!/bin/sh\necho {text} >> "$HOME/ran"\n')
        (self.origin / 'install.sh').chmod(0o755)
        run('git', 'add', '.', cwd=self.origin)
        run('git', *WHO, 'commit', '-qm', text, cwd=self.origin)
        return run('git', 'rev-parse', 'HEAD', cwd=self.origin)

    def tag(self, name, key=None, signed=True):
        sign = ['-c', 'gpg.format=ssh', '-c', f'user.signingkey={key or self.key}'] if signed else []
        run('git', *WHO, *sign, 'tag', '-s' if signed else '-a', '-m', name, name, cwd=self.origin)

    def get(self, *args, terminal=False, **env):
        """Runs it as a person would, with `terminal` as in a terminal, else as an AI's shell."""
        command = ['sh', str(self.script), *args]
        env = {'PATH': os.environ['PATH'], 'HOME': str(self.home), **env}
        if terminal:
            import pty
            master, slave = pty.openpty()
            self.addCleanup(os.close, master)
            self.addCleanup(os.close, slave)
            return subprocess.run(command, stdin=slave, capture_output=True, text=True, env=env, start_new_session=True)
        return subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, text=True, env=env, start_new_session=True)

    def ran(self):
        return (self.home / 'ran').read_text().split() if (self.home / 'ran').exists() else []

    def head(self):
        return run('git', 'rev-parse', 'HEAD', cwd=self.folder)

    def test_it_installs_the_newest_signed_release_not_main(self):
        new = self.commit('new')
        self.tag(NEW)
        self.commit('unreleased')
        done = self.get(terminal=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn(f'{NEW}: signature verified', done.stdout)
        self.assertEqual((self.ran(), self.head()), (['new'], new))
        # as a clone is, so the nightly update goes on from here
        self.assertEqual(run('git', 'rev-parse', '--abbrev-ref', 'main@{upstream}', cwd=self.folder), 'origin/main')
        self.assertEqual(run('git', 'status', '--porcelain', cwd=self.folder), '')

    def test_without_a_terminal_or_with_no_install_nothing_of_it_runs(self):
        for args in ((), ('--no-install',)):
            done = self.get(*args)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn(str(self.folder), done.stdout)
            self.assertEqual(self.ran(), [])
            self.assertTrue((self.folder / 'install.sh').exists())

    def refused(self, words='not signed with The Machine'):
        done = self.get(terminal=True)
        self.assertEqual(done.returncode, 1)
        self.assertIn(words, done.stderr)
        self.assertEqual(self.ran(), [])
        self.assertFalse(self.folder.exists())

    def test_a_newer_unsigned_tag_is_refused_not_skipped(self):
        self.commit('bad')
        self.tag(NEW, signed=False)
        self.refused()

    def test_a_tag_without_a_tag_object_is_refused(self):
        self.commit('bad')
        run('git', 'tag', NEW, cwd=self.origin)
        self.refused()

    def test_a_tag_signed_with_another_key_is_refused_whatever_this_computers_git_trusts(self):
        self.commit('bad')
        self.tag(NEW, key=self.other)
        signers = self.tmp / 'mine'
        signers.write_text('release@themachine.computer ' + ' '.join(self.other.with_suffix('.pub').read_text().split()[:2]) + '\n')
        (self.home / '.gitconfig').write_text(f'[gpg "ssh"]\n\tallowedSignersFile = {signers}\n\tprogram = true\n[gpg]\n\tminTrustLevel = undefined\n')
        self.refused()

    def test_an_old_release_under_a_newer_name_is_refused(self):
        signed = run('git', 'rev-parse', f'refs/tags/{OLD}', cwd=self.origin)
        run('git', 'update-ref', f'refs/tags/{NEWER}', signed, cwd=self.origin)
        self.refused()

    def test_no_release_or_no_connection_leaves_nothing_behind(self):
        run('git', 'tag', '-d', OLD, cwd=self.origin)
        self.refused('no release')
        self.origin.rename(self.tmp / 'gone')
        self.refused('run this again')

    def test_hooks_of_this_computers_git_do_not_run(self):
        hooks = self.home / 'hooks'
        hooks.mkdir()
        (hooks / 'post-checkout').write_text('#!/bin/sh\necho hook >> "$HOME/ran"\n')
        (hooks / 'post-checkout').chmod(0o755)
        (self.home / '.gitconfig').write_text(f'[core]\n\thooksPath = {hooks}\n')
        self.assertEqual(self.get('--no-install').returncode, 0)
        self.assertEqual(self.ran(), [])

    def test_it_goes_on_where_it_stopped(self):
        self.assertEqual(self.get('--no-install').returncode, 0)
        new = self.commit('new')
        self.tag(NEW)
        self.assertEqual(self.get('--no-install').returncode, 0)
        self.assertEqual(self.head(), new)
        (self.folder / '.git/index').unlink()  # stopped after the download, before the files were there
        (self.folder / 'install.sh').unlink()
        done = self.get('--no-install')
        self.assertTrue((self.folder / 'install.sh').exists(), done.stderr)

    def test_an_installed_machine_is_left_alone(self):
        self.assertEqual(self.get('--no-install').returncode, 0)
        before = self.head()
        config = self.home / '.local/share/personal-assistant/config.json'
        config.parent.mkdir(parents=True)
        config.write_text('{}')
        self.commit('new')
        self.tag(NEW)
        done = self.get(terminal=True)
        self.assertEqual((done.returncode, self.head(), self.ran()), (0, before, []))
        self.assertIn('installed here already', done.stdout)

    def test_a_folder_with_work_of_its_own_is_left_alone(self):
        self.assertEqual(self.get('--no-install').returncode, 0)
        (self.folder / 'install.sh').write_text('mine')
        done = self.get()
        self.assertIn('changes of its own', done.stderr)
        self.assertEqual((self.folder / 'install.sh').read_text(), 'mine')
        run('git', *WHO, 'commit', '-qam', 'mine', cwd=self.folder)
        mine = self.head()
        self.assertEqual(self.get().returncode, 1)
        self.assertEqual(self.head(), mine)

    def test_another_folder_there_is_left_alone(self):
        self.folder.mkdir(parents=True)
        (self.folder / 'notes.txt').write_text('mine')
        done = self.get()
        self.assertEqual((done.returncode, os.listdir(self.folder)), (1, ['notes.txt']))
        self.assertIn('fix: move it away', done.stderr)
        elsewhere = self.home / 'my machine'
        self.assertEqual(self.get('--no-install', '--dir', str(elsewhere)).returncode, 0)
        self.assertTrue((elsewhere / 'install.sh').exists())

    def test_it_says_what_is_missing_and_how_to_get_it(self):
        few = self.tmp / 'few'
        few.mkdir()
        for name in ('sh', 'uname', 'id', 'git', 'sed'):
            (few / name).symlink_to(subprocess.run(['sh', '-c', f'command -v {name}'], capture_output=True, text=True).stdout.strip())
        done = self.get(PATH=str(few))
        self.assertIn('ssh-keygen is missing', done.stderr)
        self.assertIn('fix: ', done.stderr)
        (few / 'git').unlink()
        (few / 'git').write_text('#!/bin/sh\necho git version 2.25.1\n')
        (few / 'git').chmod(0o755)
        (few / 'ssh-keygen').symlink_to('/usr/bin/true')
        self.assertIn('2.34 or newer', self.get(PATH=str(few)).stderr)


if __name__ == '__main__':
    unittest.main()
