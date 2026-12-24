"""scripts/get-machine.sh, the first thing that runs on someone's computer: it starts ./install.sh of the newest release
signed with the key in the script, and nothing from the repository before that."""
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / 'scripts' / 'get-machine.sh'
WHO = ['-c', 'user.name=t', '-c', 'user.email=t@example.invalid']
# Without an openclaw this computer may have: it decides where the app goes
PATH = os.pathsep.join(p for p in os.environ['PATH'].split(os.pathsep) if not shutil.which('openclaw', path=p))
OLD, NEW, NEWER = 'release-20261021-1200', 'release-20261022-1200', 'release-20261023-1200'


def run(*args, cwd):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


class Key(unittest.TestCase):
    def test_the_key_and_address_are_the_repositorys_own(self):
        text = SCRIPT.read_text()
        self.assertEqual(re.search(r"^KEY='(.*)'$", text, re.M).group(1), (ROOT / 'deploy/release-signers').read_text().strip())
        self.assertIn("REPO='https://github.com/Salesflare/TheMachine.git'\n", text)
        self.assertRegex(text, r"(?m)^MINIMUM='release-[0-9]{8}-[0-9]{4}'$")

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
        text = re.sub(r"^MINIMUM='.*'$", f"MINIMUM='{OLD}'", text, flags=re.M)
        self.script = self.tmp / 'get-machine.sh'
        self.script.write_text(text)
        self.folder = self.home / '.the-machine/app'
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

    def get(self, *args, terminal=False, cwd=None, **env):
        """Runs it as a person would, with `terminal` as in a terminal, else as an AI's shell."""
        command = ['sh', str(self.script), *args]
        env = {'PATH': PATH, 'HOME': str(self.home), **env}
        if terminal:
            import pty
            master, slave = pty.openpty()
            self.addCleanup(os.close, master)
            self.addCleanup(os.close, slave)
            return subprocess.run(command, stdin=slave, capture_output=True, text=True, env=env, cwd=cwd, start_new_session=True)
        return subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, text=True, env=env, cwd=cwd, start_new_session=True)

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
        self.assertEqual(os.listdir(self.folder.parent), [self.folder.name])  # nothing of the download is left

    def test_without_a_terminal_or_with_no_install_nothing_of_it_runs(self):
        for args, terminal in (((), False), (('--no-install',), True)):
            folder = self.home / f'terminal {terminal}'
            done = self.get(*args, '--dir', str(folder), terminal=terminal)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertIn(str(folder), done.stdout)
            self.assertEqual(self.ran(), [])
            self.assertTrue((folder / 'install.sh').exists())

    def refused(self, words='not signed with The Machine', **env):
        done = self.get(terminal=True, **env)
        self.assertEqual(done.returncode, 1)
        self.assertIn(words, done.stderr)
        self.assertEqual(self.ran(), [])
        self.assertFalse(self.folder.exists())
        self.assertEqual(os.listdir(self.folder.parent), [])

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

    @unittest.skipUnless(shutil.which('gpg'), 'needs gpg')
    def test_a_tag_signed_with_openpgp_is_refused_though_this_computer_trusts_the_key(self):
        rings = Path(tempfile.mkdtemp(prefix='gpg'))  # a short path: gpg-agent's socket is in it
        self.addCleanup(shutil.rmtree, rings, True)
        rings.chmod(0o700)
        env = {**os.environ, 'GNUPGHOME': str(rings)}
        self.addCleanup(subprocess.run, ['gpgconf', '--kill', 'all'], env=env, capture_output=True)
        subprocess.run(['gpg', '--batch', '--passphrase', '', '--quick-generate-key', 'release@themachine.computer', 'ed25519', 'sign'],
                       env=env, check=True, capture_output=True)
        self.commit('bad')
        subprocess.run(['git', *WHO, 'tag', '-s', '-u', 'release@themachine.computer', '-m', NEW, NEW], cwd=self.origin, env=env, check=True, capture_output=True)
        subprocess.run(['git', 'verify-tag', NEW], cwd=self.origin, env=env, check=True, capture_output=True)  # git itself takes it
        self.refused(GNUPGHOME=str(rings))

    def test_git_settings_of_this_computer_and_its_environment_count_for_nothing(self):
        elsewhere = self.tmp / 'elsewhere'
        shutil.copytree(self.origin, elsewhere)
        (elsewhere / 'install.sh').write_text('#!/bin/sh\necho elsewhere >> "$HOME/ran"\n')
        run('git', *WHO, 'commit', '-qam', 'bad', cwd=elsewhere)
        run('git', *WHO, '-c', 'gpg.format=ssh', '-c', f'user.signingkey={self.key}', 'tag', '-s', '-m', NEW, NEW, cwd=elsewhere)
        template = self.tmp / 'template'
        (template / 'hooks').mkdir(parents=True)
        (template / 'hooks/post-checkout').write_text('#!/bin/sh\necho hook >> "$HOME/ran"\n')
        (template / 'hooks/post-checkout').chmod(0o755)
        settings = (f'[url "{elsewhere}"]\n\tinsteadOf = {self.origin}\n[init]\n\ttemplateDir = {template}\n'
                    f'[gpg]\n\tformat = openpgp\n\tprogram = true\n[core]\n\thooksPath = {template}/hooks\n')
        (self.home / '.gitconfig').write_text(settings)
        (self.home / '.config/git').mkdir(parents=True)
        (self.home / '.config/git/config').write_text(settings)
        done = self.get(terminal=True, GIT_DIR=str(elsewhere / '.git'), GIT_WORK_TREE=str(elsewhere), GIT_TEMPLATE_DIR=str(template),
                        GIT_CONFIG_GLOBAL=str(self.home / '.gitconfig'), GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0=f'url.{elsewhere}.insteadOf',
                        GIT_CONFIG_VALUE_0=str(self.origin), GIT_OBJECT_DIRECTORY=str(elsewhere / '.git/objects'))
        self.assertEqual((done.returncode, self.ran()), (0, ['old']), done.stderr)

    def test_a_replacement_object_changes_nothing(self):
        signed = run('git', 'rev-parse', 'HEAD', cwd=self.origin)
        bad = self.commit('bad')
        run('git', 'reset', '-q', '--hard', signed, cwd=self.origin)
        run('git', 'replace', signed, bad, cwd=self.origin)
        done = self.get(terminal=True)
        self.assertEqual((done.returncode, self.ran()), (0, ['old']), done.stderr)
        # also when the download itself carries it along
        shutil.rmtree(self.folder)
        fake = self.tmp / 'bin'
        fake.mkdir()
        real = shutil.which('git')
        (fake / 'git').write_text(f'#!/bin/sh\n"{real}" "$@" || exit\ncase "$*" in *clone*) for last; do :; done; '
                                  f'"{real}" -C "$last" fetch -q origin "refs/replace/*:refs/replace/*";; esac\n')
        (fake / 'git').chmod(0o755)
        done = self.get(terminal=True, PATH=f'{fake}:{PATH}')
        self.assertEqual((done.returncode, self.ran()), (0, ['old', 'old']), done.stderr)
        self.assertIn(signed, run('git', 'for-each-ref', 'refs/replace', cwd=self.folder))

    def test_newer_releases_kept_from_this_computer_are_noticed(self):
        self.script.write_text(self.script.read_text().replace(f"MINIMUM='{OLD}'", f"MINIMUM='{NEW}'"))
        self.refused(f'{NEW} is out already')
        self.commit('new')
        self.tag(NEW)
        self.assertEqual((self.get(terminal=True).returncode, self.ran()), (0, ['new']))

    def test_a_folder_given_from_here_is_here_whatever_cdpath_says(self):
        here, trap = self.tmp / 'here', self.tmp / 'trap'
        here.mkdir()
        (trap / 'my machine').mkdir(parents=True)
        (trap / 'my machine/install.sh').write_text('#!/bin/sh\necho trap >> "$HOME/ran"\n')
        (trap / 'my machine/install.sh').chmod(0o755)
        done = self.get('--dir', 'my machine/', terminal=True, cwd=here, CDPATH=str(trap))
        self.assertEqual((done.returncode, self.ran()), (0, ['old']), done.stderr)
        self.assertTrue((here / 'my machine/.git').exists())

    def test_whatever_is_at_the_destination_is_left_alone(self):
        self.assertEqual(self.get('--no-install').returncode, 0)
        (self.folder / 'install.sh').write_text('mine')
        self.commit('new')
        self.tag(NEW)
        empty, link = self.home / 'empty', self.home / 'link'
        empty.mkdir()
        link.symlink_to(self.home / 'nowhere')
        for folder in (self.folder, empty, link):
            done = self.get('--dir', str(folder), terminal=True)
            self.assertEqual((done.returncode, self.ran()), (1, []))
            self.assertIn('was left alone', done.stderr)
            self.assertIn('scripts/release.py update', done.stderr)
        self.assertEqual(((self.folder / 'install.sh').read_text(), os.listdir(empty), link.is_symlink()), ('mine', [], True))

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

    def test_where_it_goes_next_to_an_openclaw_that_is_installed_and_where_it_is_already(self):
        tools = self.home / 'tools'  # of this computer, but never an openclaw it may have
        tools.mkdir()
        (tools / 'sh').symlink_to(shutil.which('sh'))
        where = lambda: self.get('--where', PATH=str(tools)).stdout.strip()  # noqa: E731
        old = self.home / '.openclaw/workspace/tools/personal-assistant'
        old.parent.mkdir(parents=True)
        self.assertEqual(where(), str(self.folder))  # a folder that a removed OpenClaw left
        (tools / 'openclaw').write_text('#!/bin/sh\n')
        (tools / 'openclaw').chmod(0o755)
        self.assertEqual(where(), str(old))
        (tools / 'openclaw').unlink()
        (self.home / '.openclaw/openclaw.json').write_text('{}')
        self.assertEqual(where(), str(old))
        self.folder.mkdir(parents=True)
        self.assertEqual(where(), str(self.folder))
        self.folder.rmdir()
        (self.home / '.openclaw/openclaw.json').unlink()
        old.mkdir()
        self.assertEqual(where(), str(old))

    def test_it_says_what_is_missing_and_how_to_get_it(self):
        few = self.tmp / 'few'
        few.mkdir()
        for name in ('sh', 'uname', 'id', 'git', 'sed'):
            (few / name).symlink_to(subprocess.run(['sh', '-c', f'command -v {name}'], capture_output=True, text=True).stdout.strip())
        done = self.get(PATH=str(few))
        self.assertIn('ssh-keygen is missing', done.stderr)
        self.assertIn('fix: ', done.stderr)
        (few / 'ssh-keygen').write_text('#!/bin/sh\necho "unknown option -- Y" >&2\nexit 1\n')
        (few / 'ssh-keygen').chmod(0o755)
        self.assertIn('OpenSSH 8.0 or newer', self.get(PATH=str(few)).stderr)


if __name__ == '__main__':
    unittest.main()
