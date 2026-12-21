"""The box a goal experiment's code is built in (machine/experiments/box.py): what runs there reaches nothing outside its
folder, and nothing runs when that can't be shown. The holes are cut one at a time to prove the check sees each."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

from machine.experiments import box

HERE = Path(__file__).resolve().parent.parent


def cannot():
    """Why this computer has no box: only a missing Bubblewrap or a system that refuses it, asked without our code. On our
    own CI runners only a missing one counts: with it installed, a refusal is a failure to fix there, never a skip."""
    if not sys.platform.startswith('linux') or not shutil.which('bwrap', path=box.PATHS):
        return 'no Bubblewrap here'
    if os.environ.get('RUNNER_ENVIRONMENT') == 'self-hosted':
        return ''
    plain = subprocess.run(['bwrap', '--unshare-user', '--unshare-pid', '--unshare-net', '--ro-bind', '/', '/', '--proc', '/proc', 'true'], capture_output=True, text=True)
    return f'this kernel refuses namespaces: {plain.stderr.strip()[-120:]}' if plain.returncode else ''


CANNOT = cannot()


class Refuses(unittest.TestCase):
    """On every computer, with or without Bubblewrap."""

    def test_no_bubblewrap_no_run(self):
        with tempfile.TemporaryDirectory() as work, mock.patch.object(box.shutil, 'which', return_value=None), \
                mock.patch.object(box.subprocess, 'Popen') as started:
            for attempt in (box.check, lambda: box.run(['true'], work, 5)):
                with self.assertRaisesRegex(box.Unsafe, 'not installed'):
                    attempt()
            started.assert_not_called()

    def test_not_linux(self):
        with mock.patch.object(box.sys, 'platform', 'darwin'), self.assertRaises(box.Unsafe):
            box.bwrap()

    @unittest.skipUnless(sys.platform.startswith('linux'), 'the box is Linux only')
    def test_anything_but_held_for_every_check_refuses(self):
        good = dict.fromkeys(box.CHECKS, 'held')
        answers = [('', 'did not start'), ('hello', 'did not start'), ('[]', 'did not start'), ('{}', 'not closed'),
                   (box.json.dumps({k: v for k, v in good.items() if k != 'keyring'}), 'not closed: keyring'),
                   (box.json.dumps({**good, 'localhost': 'open'}), 'not closed: localhost'),
                   (box.json.dumps({**good, 'something new': 'open'}), 'not closed: something new')]
        for output, why in answers:
            with self.subTest(output[:40]), mock.patch.object(box, 'run', return_value=box.Ran(0, output)), self.assertRaisesRegex(box.Unsafe, why):
                box.check()
        with mock.patch.object(box, 'run', return_value=box.Ran(1, box.json.dumps(good))), self.assertRaises(box.Unsafe):
            box.check()
        with mock.patch.object(box, 'run', return_value=box.Ran(0, box.json.dumps(good))):
            box.check()

    def test_never_the_home_folder_or_a_link(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(box, 'bwrap', return_value='/usr/bin/bwrap'):
            link = Path(folder) / 'link'
            link.symlink_to(folder)
            for work in (Path.home(), Path.home().parent, '/', link, Path(folder) / 'gone'):
                with self.subTest(str(work)), self.assertRaises(box.Unsafe):
                    box.command(['true'], work)


@unittest.skipIf(CANNOT, CANNOT)
class Closed(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name) / 'work'
        self.work.mkdir()

    def sh(self, script, timeout=30, **more):
        return box.run(['/bin/sh', '-c', script], self.work, timeout, **more)

    def test_check_passes_here(self):
        box.check()

    def holed(self, change):
        whole = box.command
        with mock.patch.object(box, 'command', lambda argv, work: change(whole(argv, work))), self.assertRaises(box.Unsafe) as refused:
            box.check()
        return str(refused.exception)

    def test_the_check_sees_each_hole(self):
        def without(*flags):
            return lambda line: [x for x in line if x not in flags]

        def also(*args):
            return lambda line: line[:line.index('--remount-ro')] + list(args) + line[line.index('--remount-ro'):]
        for name, change, seen in (
                ('network', without('--unshare-net'), ('namespaces', 'localhost', 'abstract socket')),
                ('processes', without('--unshare-pid'), ('namespaces',)),
                ('ipc', without('--unshare-ipc'), ('namespaces',)),
                ('files', also('--ro-bind', '/tmp', '/tmp'), ('file', 'socket')),
                ('files, writable', also('--bind', '/tmp', '/tmp'), ('file', 'write')),
                ('home', also('--ro-bind', str(HERE), str(Path.home())), ('home',)),
                ('runtime folder', also('--ro-bind', str(HERE), '/run/user'), ('runtime folder',))):
            with self.subTest(name):
                said = self.holed(change)
                for part in seen:
                    self.assertIn(part, said)

    def test_the_check_sees_an_inherited_keyring_and_environment(self):
        for part, was, now in (('keyring', 'libc.syscall(numbers[1], 1, 0) < 0', 'False'),
                               ('environment', 'os.execve(command[0], command, {})', 'os.execv(command[0], command)')):
            self.assertIn(was, box.LAUNCH)
            with self.subTest(part), mock.patch.object(box, 'LAUNCH', box.LAUNCH.replace(was, now)):
                try:
                    box.check()
                except box.Unsafe as error:
                    self.assertIn(part, str(error))
                else:
                    self.skipTest('this kernel gives no session keyring') if part == 'keyring' else self.fail('not seen')

    def test_a_hostile_command_leaves_nothing_outside(self):
        outside = Path(self.tmp.name) / 'outside'
        outside.mkdir()
        (outside / 'secret').write_text('canary')
        bare = outside / 'remote.git'
        subprocess.run(['git', 'init', '-q', '--bare', str(bare)], check=True)
        before = sorted(str(p) for p in outside.rglob('*'))
        ran = self.sh(f'''
            cat {outside}/secret; ls {Path.home()}; cat /proc/1/environ | tr "\\0" "\\n"
            ln -s {outside}/secret link; cat link; echo x > {outside}/new; echo x > link
            mount -t tmpfs none /mnt; unshare -Ur true && echo NESTED
            git init -q r && cd r && git -c user.name=x -c user.email=x@x commit -q --allow-empty -m x && git push -q {bare} HEAD:refs/heads/x && echo PUSHED
            curl -s -m 3 http://127.0.0.1 && echo REACHED; systemd-run --user true && echo RAN
            echo end''')
        self.assertTrue(ran.output.rstrip().endswith('end'), ran.output)
        for word in ('canary', 'NESTED', 'PUSHED', 'REACHED', 'RAN\n', 'SSH_AUTH_SOCK=', 'DBUS_SESSION_BUS_ADDRESS='):
            self.assertNotIn(word, ran.output)
        self.assertEqual(sorted(str(p) for p in outside.rglob('*')), before)
        self.assertEqual((outside / 'secret').read_text(), 'canary')
        self.assertFalse(subprocess.run(['git', '-C', str(bare), 'for-each-ref'], capture_output=True, text=True).stdout)

    def test_work_is_kept_and_the_exit_code_told(self):
        ran = self.sh('echo made > file; echo said; exit 3')
        self.assertEqual((ran.code, ran.output, ran.timed_out), (3, 'said\n', False))
        self.assertEqual((self.work / 'file').read_text(), 'made\n')

    def gone(self, name):
        """No process outside still has this word on its command line."""
        for _ in range(50):
            if subprocess.run(['pgrep', '-f', name], capture_output=True).returncode:
                return True
            time.sleep(.1)
        return False

    def test_time_and_stop_end_everything_it_started(self):
        mark = f'box-test-{os.getpid()}'
        forks = f'for i in 1 2 3; do setsid sh -c "sleep 60; : {mark}" & done; echo up; wait'
        started = time.monotonic()
        ran = self.sh(forks, timeout=2)
        self.assertEqual((ran.code, ran.timed_out), (None, True))
        self.assertTrue(self.gone(mark))
        ran = self.sh(forks, started=lambda stop: threading.Timer(1, stop).start())
        self.assertEqual((ran.code, ran.timed_out), (None, False))
        self.assertTrue(self.gone(mark))
        self.assertLess(time.monotonic() - started, 30)

    def test_endless_output_is_capped(self):
        ran = self.sh('yes | head -c 50000000; echo; echo last line')
        self.assertLessEqual(len(ran.output), box.OUTPUT)
        self.assertTrue(ran.output.endswith('last line\n'))


if __name__ == '__main__':
    unittest.main()
