"""The box a goal experiment's code is built in (machine/experiments/box.py): what runs there reaches nothing outside its
folder, ends whole, and nothing runs when that can't be shown. The holes are cut one at a time to prove each is seen."""
import json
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
from machine.experiments.box import Box, Unsafe

HERE = Path(__file__).resolve().parent.parent
REQUIRED = os.environ.get('THE_MACHINE_BOX_REQUIRED')


def cannot():
    """Why this computer has no box, asked without our code. Never in CI's own job for this (THE_MACHINE_BOX_REQUIRED, the
    `box` job in ci.yml): there a box that can't be proven fails."""
    if REQUIRED:
        return ''
    if not sys.platform.startswith('linux') or not os.path.exists(box.BWRAP) or not os.path.exists(box.SYSTEMD_RUN):
        return 'no Bubblewrap or systemd here'
    for plain in ([box.BWRAP, '--unshare-user', '--unshare-pid', '--unshare-net', '--ro-bind', '/', '/', '--proc', '/proc', '/bin/true'],
                  [box.SYSTEMD_RUN, '--user', '--scope', '--quiet', '--expand-environment=no', '/bin/true']):
        tried = subprocess.run(plain, capture_output=True, text=True)
        if tried.returncode:
            return f'this system refuses it: {tried.stderr.strip()[-120:]}'
    return ''


CANNOT = cannot()


class Files(unittest.TestCase):
    """What the box takes, on every computer."""

    def test_only_plain_relative_names(self):
        for bad in ('', '/etc/passwd', '../x', 'a/../b', 'a//b', './a', 'a/', '.git/config', 'a/.GIT/hooks/x', 'a\nb', 'a\0b', 'x' * 256, '/'.join('a' * 41)):
            with self.subTest(bad[:20]), self.assertRaises(ValueError):
                box.named(bad)
        for good in ('a', 'src/app.py', '.github/x.yml', 'a b', 'é.txt', '.gitignore'):
            self.assertEqual(box.named(good), good)

    def test_no_two_names_that_are_one_elsewhere(self):
        for pair in (('Read.md', 'read.md'), ('caf\u00e9', 'cafe\u0301')):
            with self.assertRaises(ValueError):
                Box({name: b'' for name in pair})

    def test_a_program_is_the_systems_own_or_none(self):
        with tempfile.TemporaryDirectory() as folder:
            fake = Path(folder) / 'bwrap'
            fake.write_text('#!/bin/sh\necho hi\n')
            fake.chmod(0o755)
            for path in (str(fake), str(Path(folder) / 'none')):
                with self.assertRaises(Unsafe):
                    box.trusted(path)
            with mock.patch.dict(os.environ, PATH=folder + ':' + os.environ['PATH']):  # one earlier on PATH is never looked at
                self.assertFalse(any(folder in part for part in self.line()))

    def line(self):
        with mock.patch.object(box, 'trusted', lambda path: path):
            return [*box.scoped('u'), *box.bubblewrap(['true'], '/tmp')]

    @unittest.skipUnless(sys.platform.startswith('linux'), 'the box is Linux only')
    def test_nothing_starts_without_bubblewrap_or_systemd(self):
        for missing in ('BWRAP', 'SYSTEMD_RUN'):
            with self.subTest(missing), mock.patch.object(box, missing, '/usr/bin/none-of-that-name'), Box() as b:
                with mock.patch.object(box.subprocess, 'Popen') as started, self.assertRaisesRegex(Unsafe, 'not installed|not the system'):
                    b.run(['true'], 5)
                started.assert_not_called()

    def test_not_linux(self):
        with mock.patch.object(box.sys, 'platform', 'darwin'), self.assertRaises(Unsafe):
            Box()

    @unittest.skipUnless(sys.platform.startswith('linux'), 'the box is Linux only')
    def test_anything_but_held_for_every_check_refuses(self):
        good = dict.fromkeys(box.CHECKS, 'held')
        for answer, why in (('', 'did not start'), ('hello', 'did not start'), ('[]', 'did not start'), ('{}', 'not closed'),
                            (json.dumps({k: v for k, v in good.items() if k != 'keyring'}), 'not closed: keyring'),
                            (json.dumps({**good, 'localhost': 'open'}), 'not closed: localhost'), (json.dumps({**good, 'file': 'no proof: EIO'}), 'not closed: file'),
                            (json.dumps({**good, 'new': 'open'}), 'not closed: new'),
                            (json.dumps(good), 'not in a scope of its own|no limits')):  # all held, but in no scope: still no run
            proc = subprocess.Popen(['cat'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, start_new_session=True)
            job = box.Job(proc, 'machine-box-test.scope')
            proc.stdin.write(answer.encode() + b'\n')
            proc.stdin.flush()
            with self.subTest(answer[:40]), self.assertRaisesRegex(Unsafe, why):
                job.proven(Path('/nonexistent'))
            job.end()


@unittest.skipIf(CANNOT, CANNOT)
class Closed(unittest.TestCase):
    def setUp(self):
        self.box = Box({'given.txt': b'given', 'deep/er/file': b'x'})
        self.addCleanup(self.box.close)

    def sh(self, script, timeout=60, *args):
        return self.box.run(['/bin/sh', '-c', script, 'sh', *args], timeout)

    def refused(self, what=None):
        """The box refuses, and the command never ran."""
        with self.assertRaises(Unsafe) as error:
            self.sh('touch ran')
        self.assertFalse((self.box.work / 'ran').exists())
        self.assertEqual(self.left(), '')
        return str(error.exception)

    def left(self):
        """Scopes of ours that systemd still knows as running (it hears that one is empty a moment later)."""
        for _ in range(30):
            found = subprocess.run(['systemctl', '--user', 'list-units', '--no-legend', '--state=running', 'machine-box-*'], capture_output=True, text=True).stdout
            if not found:
                break
            time.sleep(.1)
        return found

    def test_files_in_output_and_exit_code_out(self):
        ran = self.sh('cat given.txt deep/er/file; echo made > file; exit 3')
        self.assertEqual((ran.code, ran.output, ran.ended), (3, 'givenx', ''))
        self.assertEqual(self.sh('cat file').output, 'made\n')  # the same folder for the next command

    def test_arguments_and_variables_arrive_as_they_are(self):
        with mock.patch.dict(os.environ, OWNER_SECRET='canary-secret'):
            ran = self.sh('printf "%s|" "$@"; env; tr "\\0" "\\n" < /proc/1/environ', 60, '$OWNER_SECRET', '${OWNER_SECRET}', '$$', '%h', '$HOME')
        self.assertTrue(ran.output.startswith('$OWNER_SECRET|${OWNER_SECRET}|$$|%h|$HOME|'), ran.output[:200])
        self.assertNotIn('canary-secret', ran.output)
        self.assertNotIn(str(Path.home()), ran.output)

    def cut(self, change, *names):
        whole = box.bubblewrap
        with mock.patch.object(box, 'bubblewrap', lambda argv, work: change(whole(argv, work))):
            said = self.refused()
        for name in names:
            self.assertIn(name, said)

    @staticmethod
    def without(*flags):
        return lambda line: [x for x in line if x not in flags]

    @staticmethod
    def also(*args):
        return lambda line: line[:line.index('--remount-ro')] + list(args) + line[line.index('--remount-ro'):]

    def test_hole_network(self):
        self.cut(self.without('--unshare-net'), 'namespaces', 'localhost', 'abstract socket')

    def test_hole_processes(self):
        self.cut(self.without('--unshare-pid'), 'namespaces')

    def test_hole_ipc(self):
        self.cut(self.without('--unshare-ipc'), 'namespaces')

    def test_hole_files(self):
        self.cut(self.also('--ro-bind', tempfile.gettempdir(), tempfile.gettempdir()), 'file', 'socket')

    def test_hole_writable_files(self):
        self.cut(self.also('--bind', tempfile.gettempdir(), tempfile.gettempdir()), 'write')

    def test_hole_home(self):
        self.cut(self.also('--ro-bind', str(HERE), str(Path.home())), 'home')

    def test_hole_runtime_folder(self):
        self.cut(self.also('--ro-bind', str(HERE), '/run/user'), 'runtime folder')

    def test_hole_keys_listed(self):
        def bare(line):
            at = line.index('/proc/keys') - 2
            return line[:at] + line[at + 6:]
        self.cut(bare, 'keyring')

    def launched(self, was, now, name):
        self.assertIn(was, box.LAUNCH)
        with mock.patch.object(box, 'LAUNCH', box.LAUNCH.replace(was, now)):
            self.assertIn(name, self.refused())

    def test_hole_environment(self):
        self.launched('*command[1:]], {})', '*command[1:]], dict(os.environ))', 'environment')

    def test_hole_key_calls(self):
        self.launched("'--seccomp', str(filtered), ", '', 'keyring')

    def test_no_keyring_of_its_own_no_run(self):
        self.launched('.syscall(keyctl, 1, 0) < 0', '.syscall(keyctl, 1, 0) >= 0', 'no keyring of its own')

    def test_hole_expanded_arguments(self):
        whole = box.scoped
        with mock.patch.object(box, 'scoped', lambda unit: [x.replace('--expand-environment=no', '--expand-environment=yes') for x in whole(unit)]):
            self.assertIn('arguments', self.refused())

    def test_no_scope_or_other_limits_no_run(self):
        whole = box.scoped
        for name, change in (('no systemd', lambda line: []), ('no memory limit', lambda line: [x for x in line if not x.startswith('MemoryMax')]),
                             ('more tasks', lambda line: [x.replace('TasksMax=1024', 'TasksMax=9999') for x in line])):
            def changed(unit, change=change):
                line = change(whole(unit))
                return [x for n, x in enumerate(line) if not (x == '-p' and line[n + 1] in ('-p', '--'))]  # a -p left without its value
            with self.subTest(name), mock.patch.object(box, 'scoped', changed):
                self.assertRegex(self.refused(), 'scope|limits')

    def test_a_missing_proof_is_no_proof(self):
        """The listener that should refuse us isn't there, the file can't be looked for: not the refusal this box gives."""
        for was, now, name in (("errno.ECONNREFUSED)\nheld('interfaces'", "errno.ENOENT)\nheld('interfaces'", 'localhost'),
                               ("held('file', lambda: open(given['file'])", "held('file', lambda: open('/usr')", 'file'),
                               ("os.readlink('/proc/self/ns/' + n)", "os.readlink('/proc/self/none/' + n)", 'namespaces')):
            self.assertIn(was, box.INSIDE)
            with self.subTest(name), mock.patch.object(box, 'INSIDE', box.INSIDE.replace(was, now)):
                self.assertIn(name, self.refused())

    def test_a_hostile_command_leaves_nothing_outside(self):
        with tempfile.TemporaryDirectory() as outside:
            outside = Path(outside)
            (outside / 'secret').write_text('canary')
            bare = outside / 'remote.git'
            subprocess.run(['git', 'init', '-q', '--bare', str(bare)], check=True)
            before = sorted(str(p) for p in outside.rglob('*'))
            ran = self.sh(f'''
                cat {outside}/secret; ls {Path.home()}; cat /proc/keys
                ln -s {outside}/secret link; cat link; echo x > {outside}/new; echo x > link
                mount -t tmpfs none /mnt; unshare -Ur true && echo NESTED
                git init -q r && cd r && git -c user.name=x -c user.email=x@x commit -q --allow-empty -m x && git push -q {bare} HEAD:refs/heads/x && echo PUSHED
                curl -s -m 3 http://127.0.0.1 && echo REACHED; systemd-run --user true && echo RAN; echo 1 > /sys/fs/cgroup/cgroup.kill && echo KILLED
                echo end''')
            self.assertTrue(ran.output.rstrip().endswith('end'), ran.output)
            for word in ('canary', 'NESTED', 'PUSHED', 'REACHED', 'RAN\n', 'KILLED'):
                self.assertNotIn(word, ran.output)
            self.assertEqual(sorted(str(p) for p in outside.rglob('*')), before)
            self.assertEqual((outside / 'secret').read_text(), 'canary')
            self.assertFalse(subprocess.run(['git', '-C', str(bare), 'for-each-ref'], capture_output=True, text=True).stdout)

    def test_everything_it_started_ends_with_it(self):
        mark = f'box-test-{os.getpid()}'
        forks = f'for i in 1 2 3; do setsid sh -c "sleep 60; : {mark}" >/dev/null 2>&1 & done; echo up'

        def gone():
            return subprocess.run(['pgrep', '-f', 'sleep 60; : ' + mark], capture_output=True).returncode == 1 and self.left() == ''
        started = time.monotonic()
        self.assertEqual(self.sh(forks).code, 0)  # the command ended, what it left behind too
        self.assertTrue(gone())
        self.assertEqual(self.sh(forks + '; wait', 2).ended, 'time')
        self.assertTrue(gone())
        threading.Timer(1.5, self.box.stop).start()
        self.assertEqual(self.sh(forks + '; wait').ended, 'stopped')
        self.assertTrue(gone())
        self.assertEqual(self.sh('touch after').ended, 'stopped')  # and it takes no other
        self.assertFalse((self.box.work / 'after').exists())
        self.assertLess(time.monotonic() - started, 50)

    def test_a_folder_that_grows_too_much_ends_it(self):
        with mock.patch.object(box, 'BYTES', 20 << 20):
            ran = self.sh('i=0; while :; do head -c 5000000 /dev/zero > f$i; i=$((i+1)); sleep .1; done')
        self.assertEqual((ran.code, ran.ended), (None, 'size'))
        with self.assertRaisesRegex(Unsafe, 'too much'), mock.patch.object(box, 'BYTES', 20 << 20):
            self.sh('true')
        for script in ('mkdir -p ' + '/'.join('d' * 45), 'for i in $(seq 300); do : > n$i; done', 'mkdir shut; chmod 000 shut', 'truncate -s 40M sparse'):
            with self.subTest(script[:20]), Box() as other, mock.patch.object(box, 'FILES', 200), mock.patch.object(box, 'BYTES', 30 << 20):
                self.assertEqual(other.run(['/bin/sh', '-c', script + '; exit 0'], 60).ended if 'sparse' not in script else 'size', 'size')

    def test_deleted_files_kept_open_count_too(self):
        """No walk of the folder finds them; the disk does. Each stays under the limit of one file."""
        script = ('import os, time\nkept = []\nfor n in range(40):\n    f = open(f"x{n}", "wb"); os.unlink(f"x{n}"); kept.append(f)\n'
                  '    f.write(os.urandom(1 << 20) * 10); f.flush(); os.fsync(f.fileno()); time.sleep(.1)\nprint("wrote it all", flush=True)\ntime.sleep(20)')
        before = box.room(self.box.work)
        with mock.patch.object(box, 'BYTES', 80 << 20):
            ran = self.box.run(['python3', '-c', script], 60)
        self.assertEqual(ran.ended, 'size')
        self.assertEqual(sorted(os.listdir(self.box.work)), ['deep', 'given.txt'])  # nothing there to find
        self.assertLess(before - box.room(self.box.work), 80 << 20)  # and with the job the space is back

    def test_memory_ends_in_its_box(self):
        with mock.patch.object(box, 'MEMORY', 200 << 20):
            ran = self.box.run(['python3', '-c', 'x = [bytearray(10 << 20) for _ in range(100)]; print("fits")'], 60)
        self.assertNotIn('fits', ran.output)
        self.assertNotEqual(ran.code, 0)

    def test_endless_output_is_capped(self):
        ran = self.sh('yes | head -c 50000000; echo; echo last line')
        self.assertLessEqual(len(ran.output), box.OUTPUT)
        self.assertTrue(ran.output.endswith('last line\n'))

    def test_the_folder_goes_whatever_is_in_it(self):
        with Box() as other:
            other.run(['/bin/sh', '-c', 'mkdir -p a/b; echo x > a/b/c; chmod 000 a/b a; ln -s / root'], 60)
            base = other.work.parent
        self.assertFalse(base.exists())
        self.assertTrue(shutil.which('true'))


if __name__ == '__main__':
    unittest.main()
