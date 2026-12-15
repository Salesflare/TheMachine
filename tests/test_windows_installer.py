"""install.ps1's own steps inside WSL: a first install and a rerun take signed releases only, and its Node check is the
installer's."""
import base64
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import installer

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = (ROOT / 'install.ps1').read_text(encoding='utf-8')
APP = '.openclaw/workspace/tools/personal-assistant'
GET = re.search(r"\$getMachine = @'\n(.*?\n)'@\n", SCRIPT, re.S).group(1)
# Stands in for scripts/release.py (tests/test_release.py covers the real one)
RELEASE = '''import os, sys
from pathlib import Path
if sys.argv[1:] == ['verify']:
    sys.exit(os.environ.get('UNSURE')) if 'UNSURE' in os.environ else print('release-20261021-1200: signed with the release key, commit ' + os.environ['RELEASE'])
else:
    Path(os.environ['HOME'], 'asked').write_text(' '.join(sys.argv[1:]))
    sys.exit(os.environ.get('REFUSE'))
'''


def git(*args, cwd):
    return subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', *args], cwd=cwd, check=True,
                          capture_output=True, text=True).stdout.strip()


@unittest.skipIf(os.name == 'nt', 'these steps run in Linux, inside WSL')
class GettingTheMachine(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home, self.origin = Path(tmp.name, 'home'), Path(tmp.name, 'origin')
        self.home.mkdir()
        self.bin = Path(tmp.name, 'bin')  # python3 as this test runs it: a version manager's shim wants the real HOME
        self.bin.mkdir()
        (self.bin / 'python3').symlink_to(sys.executable)
        (self.origin / 'scripts').mkdir(parents=True)
        git('init', '-q', '-b', 'main', cwd=self.origin)
        (self.origin / 'scripts/release.py').write_text(RELEASE)
        git('add', '.', cwd=self.origin)
        git('commit', '-q', '-m', 'released', cwd=self.origin)
        self.release = git('rev-parse', 'HEAD', cwd=self.origin)

    def bash(self, text, **env):
        return subprocess.run(['bash', '-c', f'app=~/{APP}\n{text}'], capture_output=True, text=True,
                              env={'PATH': f"{self.bin}:{os.environ['PATH']}", 'HOME': str(self.home), 'RELEASE': self.release, **env})

    def step(self, **env):
        return self.bash(re.search(r'In-Wsl \$user \("app=\$app`n" \+ @\'\n(.*?)\n\'@\)', SCRIPT, re.S).group(1), **env)

    def get(self):
        """The step before it, with the script it carries, against a repository of this test's own."""
        before = re.search(r'In-Wsl \$user \("(.*?)" \+ \$getMachine\)', SCRIPT).group(1).replace('`n', '\n')
        return self.bash(before + GET.replace('https://github.com/Salesflare/TheMachine.git', str(self.origin)))

    def installed(self, config):
        """The folder as an earlier run left it, with unreleased work on main since."""
        git('clone', '-q', str(self.origin), str(self.home / APP), cwd=self.origin)
        if config:
            (self.home / '.local/share/personal-assistant').mkdir(parents=True)
            (self.home / '.local/share/personal-assistant/config.json').write_text('{}')
        git('commit', '-q', '--allow-empty', '-m', 'unreleased', cwd=self.origin)
        return git('rev-parse', 'HEAD', cwd=self.home / APP)

    def test_it_carries_the_script_that_checks_the_signature_first(self):
        self.assertEqual(GET, (ROOT / 'scripts/get-machine.sh').read_text(), 'copy scripts/get-machine.sh into $getMachine in install.ps1')
        self.assertNotIn('git clone', SCRIPT.replace(GET, ''))

    @unittest.skipIf(hasattr(os, 'geteuid') and os.geteuid() == 0, 'it refuses root')
    def test_a_first_install_without_a_signed_release_leaves_nothing(self):
        git('tag', '-a', 'release-20991231-2359', '-m', 'unsigned', cwd=self.origin)
        done = self.get()
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("not signed with The Machine's release key", done.stderr)
        self.assertFalse((self.home / APP).exists())

    def test_settings_without_the_app_stop_with_the_reason(self):
        (self.home / '.local/share/personal-assistant').mkdir(parents=True)
        (self.home / '.local/share/personal-assistant/config.json').write_text('{}')
        self.get()
        done = self.step()
        self.assertEqual(done.returncode, 1)
        self.assertIn('in another folder', done.stdout)

    def test_a_rerun_updates_to_a_signed_release_never_to_main(self):
        before = self.installed(config=True)
        self.assertEqual(self.get().returncode, 0)  # it is here: left alone
        self.assertEqual(self.step().returncode, 0)
        self.assertEqual((self.home / 'asked').read_text(), 'update')
        self.assertEqual(git('rev-parse', 'HEAD', cwd=self.home / APP), before)

    def test_unreleased_code_of_main_goes_back_to_the_release_unless_the_owner_changed_something(self):
        self.installed(config=True)
        app = self.home / APP
        git('pull', '-q', '--ff-only', cwd=app)  # as this installer did
        ahead = git('rev-parse', 'HEAD', cwd=app)
        self.assertNotEqual(ahead, self.release)
        done = self.step(UNSURE='no release')
        self.assertEqual((done.returncode, git('rev-parse', 'HEAD', cwd=app)), (1, ahead))
        self.assertIn('could not be checked', done.stdout)
        (app / 'mine').write_text('x')
        self.assertEqual((self.step().returncode, git('rev-parse', 'HEAD', cwd=app)), (0, ahead))
        git('add', 'mine', cwd=app)
        git('commit', '-q', '-m', 'mine', cwd=app)
        own = git('rev-parse', 'HEAD', cwd=app)
        self.assertEqual((self.step().returncode, git('rev-parse', 'HEAD', cwd=app)), (0, own))
        git('reset', '-q', '--hard', ahead, cwd=app)
        done = self.step()
        self.assertEqual((done.returncode, git('rev-parse', 'HEAD', cwd=app)), (0, self.release), done.stderr)
        self.assertIn('on the signed release now', done.stdout)

    def test_a_failed_step_fails_also_when_wsls_own_shell_reads_the_line_first(self):
        line = re.search(r'--exec bash -c "(echo \$encoded .*)"\n', SCRIPT).group(1)
        self.assertEqual(SCRIPT.count(' -- bash -'), 2)  # only in what it says at the end
        self.assertNotIn('$', line.replace('$encoded', ''))
        for code in (0, 3):
            file = self.home / 'step.sh'
            encoded = base64.b64encode(f'rm -f "$0"\nexit {code}\n'.encode()).decode()
            done = self.bash(line.replace('$encoded', encoded).replace('/tmp/the-machine-step.sh', str(file)))
            self.assertEqual((done.returncode, file.exists()), (code, False), done.stderr)

    def test_a_refused_update_stops_and_says_what_to_do(self):
        self.installed(config=True)
        done = self.step(REFUSE='Unsigned update refused')
        self.assertNotEqual(done.returncode, 0)
        self.assertIn('run this command again', done.stdout)

    def test_a_first_install_that_stopped_halfway_is_left_for_the_installer_to_move(self):
        before = self.installed(config=False)
        self.assertEqual(self.step().returncode, 0)
        self.assertFalse((self.home / 'asked').exists())
        self.assertEqual(git('rev-parse', 'HEAD', cwd=self.home / APP), before)


class NodeCheck(unittest.TestCase):
    def test_node_is_updated_unless_openclaw_installs_with_it(self):
        code = re.search(r"node -e '(.*?)'", SCRIPT).group(1)
        for text in ('22.13.0', '24.16.0', '24.22.0', '24.22.1', '24.23.0', '26.1.0', '26.12.0', '26.12.1', '26.13.0', '27.0.0'):
            with self.subTest(version=text):
                done = subprocess.run(['node', '-e', code.replace('process.versions.node', repr(text))], capture_output=True)
                fits = installer.supported_node(installer.version_tuple(text), installer.OPENCLAW_NODE_FLOORS)
                self.assertEqual(done.returncode == 0, fits)


if __name__ == '__main__':
    unittest.main()
