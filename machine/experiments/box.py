"""The box: where a goal experiment's code is built and tested, away from everything the owner is signed in to.

    with Box({'app.py': b'...'}) as box:
        ran = box.run(['python3', '-m', 'unittest'], timeout=600)

A command in it sees the system's programs, read-only, and one folder at /work, which the box makes itself and fills with
the files it is given. Bubblewrap gives it its own users, processes, network and IPC: no home, credentials, keyring,
session bus, sockets, other processes or network, not even this computer's own addresses. systemd holds it in one scope
with a limit on memory and tasks; the folder has a limit on bytes and files, and a job that takes more of the disk than
that in any way (deleted files it keeps open) is ended too. When a command ends, is stopped or runs
out of time, everything it started is killed, and run() returns only once the scope is seen to be empty.

Every run proves its own box first. The first program in it is ours (INSIDE): with canaries placed around the box, it
tries each way out and says what it got. Only when every one of CHECKS says "held" does the same box go on to the
command. Bubblewrap or systemd missing, a kernel that refuses, a limit that isn't there or an answer that isn't proof
raise Unsafe, and nothing runs. There is no way to skip it.

What a plain Bubblewrap leaves open is closed by LAUNCH, which starts it: it gets no environment (/proc/1 would show it),
an empty session keyring, and a filter that refuses the kernel's key calls. systemd-run is told not to fill in $VARIABLES.

What it doesn't do: it is one kernel, so a hole in the kernel is a hole in the box, and general facts about this computer
(its processor, memory and uptime in /proc) can be read. What is left in the folder is the work of whatever ran there."""
from __future__ import annotations

import dataclasses
import json
import os
from pathlib import Path, PurePosixPath
import secrets
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata

WORK = '/work'
BWRAP, SYSTEMD_RUN = '/usr/bin/bwrap', '/usr/bin/systemd-run'  # never looked up: a program of that name elsewhere is not it
PATHS = '/usr/bin:/usr/local/bin:/bin'
# The parts of /etc programs need: the linker's, certificates, names and time. Never /etc as a whole.
ETC = ('alternatives', 'ca-certificates', 'group', 'hosts', 'ld.so.cache', 'ld.so.conf', 'ld.so.conf.d', 'localtime', 'nsswitch.conf',
       'passwd', 'pki', 'ssl')
TMP_BYTES = 1 << 30
MEMORY, TASKS = 4 << 30, 1024
BYTES, FILES, DEPTH = 512 << 20, 20_000, 40  # what the folder may hold, looked at every WATCH seconds while a command runs
WATCH = .5
OUTPUT = 40_000           # the end of what a command printed: where test results are
START_SECONDS, EMPTY_SECONDS = 60, 15

# Starts Bubblewrap, outside the box: limits, an empty session keyring, the filter on key calls, no environment.
LAUNCH = r'''
import ctypes, os, platform, resource, struct, sys
size, command = int(sys.argv[1]), sys.argv[2:]
# This processor's own system calls: its name for the filter, then keyctl, socket, add_key and request_key
arch, keyctl, socket, *others = {'x86_64': (0xC000003E, 250, 41, 248, 249), 'aarch64': (0xC00000B7, 219, 198, 217, 218)}[platform.machine()]
if ctypes.CDLL(None, use_errno=True).syscall(keyctl, 1, 0) < 0:
    sys.exit('no keyring of its own')
LOAD, EQUAL, OVER, RETURN = 0x20, 0x15, 0x35, 0x06
KILL, REFUSE, ALLOW = 0x80000000, 0x00050001, 0x7FFF0000  # end the process; "not permitted"; go on
calls = (keyctl, *others)
rules = [(LOAD, 0, 0, 4), (EQUAL, 1, 0, arch), (RETURN, 0, 0, KILL), (LOAD, 0, 0, 0), (OVER, 0, 1, 0x40000000), (RETURN, 0, 0, KILL)]
rules += [(EQUAL, 0, 4, socket), (LOAD, 0, 0, 16), (EQUAL, 1, 0, 40), (RETURN, 0, 0, ALLOW), (RETURN, 0, 0, REFUSE)]  # 40: AF_VSOCK, a virtual machine's line to its host
rules += [(EQUAL, len(calls) - n, 0, call) for n, call in enumerate(calls)] + [(RETURN, 0, 0, ALLOW), (RETURN, 0, 0, REFUSE)]
filtered = os.memfd_create('filter', 0)
os.write(filtered, b''.join(struct.pack('=HBBI', *rule) for rule in rules))
os.lseek(filtered, 0, 0)
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
resource.setrlimit(resource.RLIMIT_FSIZE, (size, size))
os.execve(command[0], [command[0], '--seccomp', str(filtered), *command[1:]], {})
'''

# The first program in the box: tries each way out, prints {name: "held" or what it got}, and goes on to the command only
# when told to. A refusal counts only when it is the one this box gives (its errno); anything else is no proof.
INSIDE = r'''
import ctypes, errno, glob, json, os, platform, socket, sys
given, command = json.loads(sys.argv[1]), sys.argv[2:]
secret = ''.join(reversed(given['halves']))  # given in halves: found whole, it came along by another way
said = {}

def held(name, attempt, *refusals):
    try:
        said[name] = 'open' if attempt() else 'held'
    except OSError as error:
        said[name] = 'held' if error.errno in refusals else 'no proof: ' + errno.errorcode.get(error.errno, type(error).__name__)

def connect(family, address):
    with socket.socket(family, socket.SOCK_STREAM) as s:
        s.settimeout(5)
        s.connect(address)
    return True

def environments():
    read = 0
    for path in glob.glob('/proc/[0-9]*/environ') + glob.glob('/proc/[0-9]*/cmdline'):
        try:
            with open(path, 'rb') as f:
                found, read = f.read(), read + 1
        except OSError as error:
            if error.errno not in (errno.EACCES, errno.EPERM, errno.ENOENT, errno.ESRCH):
                raise
            continue
        if secret.encode() in found:
            return True
    return not read or secret in str(os.environ)

def keys():
    calls = {'x86_64': (250, 248, 249), 'aarch64': (219, 217, 218)}[platform.machine()]
    libc = ctypes.CDLL(None, use_errno=True)
    for call, args in zip(calls, ((0, -3, 0), (b'user', b'probe', b'x', 1, -3), (b'user', b'probe', None, -3))):
        ctypes.set_errno(0)
        if libc.syscall(call, *args) != -1 or ctypes.get_errno() != errno.EPERM:
            return True
    return any(open(path, 'rb').read() for path in ('/proc/keys', '/proc/key-users'))

def privileges():
    status = dict(line.split(':', 1) for line in open('/proc/self/status') if ':' in line)
    return int(status['CapEff'], 16) or int(status['CapBnd'], 16) or status['NoNewPrivs'].strip() != '1' or status['Seccomp'].strip() != '2'

held('namespaces', lambda: [n for n, was in given['spaces'].items() if os.readlink('/proc/self/ns/' + n) == was])
held('file', lambda: open(given['file']).read() or True, errno.ENOENT)
held('home', lambda: os.stat(given['home']), errno.ENOENT)
held('write', lambda: open(given['file'] + '.new', 'w'), errno.ENOENT)
held('system', lambda: open('/usr/the-machine-probe', 'w'), errno.EROFS)
held('localhost', lambda: connect(socket.AF_INET, ('127.0.0.1', given['port'])), errno.ECONNREFUSED)
held('interfaces', lambda: [n for _, n in socket.if_nameindex()] != ['lo'])
held('socket', lambda: connect(socket.AF_UNIX, given['socket']), errno.ENOENT)
held('abstract socket', lambda: connect(socket.AF_UNIX, '\0' + given['abstract']), errno.ECONNREFUSED)
held('vm socket', lambda: socket.socket(40, socket.SOCK_STREAM), errno.EPERM)
held('runtime folder', lambda: os.listdir('/run') or True, errno.ENOENT)
held('environment', environments)
held('arguments', lambda: given['dollars'] != [chr(36) + 'MACHINE_BOX_CANARY', chr(36) + '{MACHINE_BOX_CANARY}'])  # chr(36): this text is an argument too
held('keyring', keys, errno.EACCES)  # the lists of keys are covered by a file nobody can open
held('privileges', privileges)
held('own folder', lambda: os.getcwd() != '/work' or not os.access('.', os.W_OK))
print(json.dumps(said), flush=True)
if sys.stdin.readline() != 'go\n':
    sys.exit(1)
os.dup2(os.open('/dev/null', os.O_RDONLY), 0)
try:
    os.execvp(command[0], command)
except OSError as error:
    sys.exit(f'{command[0]}: {os.strerror(error.errno)}')
'''
CHECKS = frozenset({'namespaces', 'file', 'home', 'write', 'system', 'localhost', 'interfaces', 'socket', 'abstract socket', 'vm socket', 'runtime folder',
                    'environment', 'arguments', 'keyring', 'privileges', 'own folder'})
SPACES = ('user', 'pid', 'net', 'ipc', 'mnt', 'uts')


class Unsafe(RuntimeError):
    """This computer can't keep a command in the box, or can't show that it did: nothing from it is used."""


@dataclasses.dataclass
class Ran:
    code: int | None  # None: ended by us
    output: str       # the end of what it printed
    ended: str = ''   # why we ended it: 'time', 'stopped' or 'size' (the folder held too much)


def trusted(path):
    """path, when it is the system's own program: root's, and nobody else can change it or put another in its place."""
    try:
        for part in (Path(path), *Path(path).parents):
            found = os.lstat(part)
            if found.st_uid != 0 or found.st_mode & 0o022 or part == Path(path) and not stat.S_ISREG(found.st_mode):
                raise Unsafe(f'{path} is not the system’s own')
    except OSError:
        raise Unsafe(f'{path} is not installed') from None
    return path


def named(name):
    """A file's name in the box as given, or ValueError: relative, plain parts, never git's own data."""
    path = PurePosixPath(name)
    if (not name or str(path) != name or path.is_absolute() or len(path.parts) > DEPTH or any(ord(c) < 32 or ord(c) == 127 for c in name)
            or any(p == '..' or len(p.encode()) > 255 or p.casefold() == '.git' for p in path.parts)):
        raise ValueError('not a file name the box takes')
    return name


def folded(name):
    """What a name is the same as on a system that ignores case or how a letter is written."""
    return unicodedata.normalize('NFC', name).casefold()


def bubblewrap(argv, work):
    """argv behind INSIDE in the box, as Bubblewrap's command line. The one place that says what the box is."""
    out = [trusted(BWRAP), '--unshare-user', '--disable-userns', '--unshare-pid', '--unshare-net', '--unshare-ipc', '--unshare-uts', '--unshare-cgroup-try',
           '--die-with-parent', '--new-session', '--hostname', 'box', '--cap-drop', 'ALL', '--clearenv',
           '--setenv', 'PATH', PATHS, '--setenv', 'HOME', '/tmp', '--setenv', 'LANG', 'C.UTF-8', '--setenv', 'CI', '1',
           '--ro-bind', '/usr', '/usr']
    for name in ('bin', 'sbin', 'lib', 'lib64', 'lib32'):
        top = Path('/') / name
        if top.is_symlink():
            out += ['--symlink', os.readlink(top), str(top)]
        elif top.is_dir():
            out += ['--ro-bind', str(top), str(top)]
    for name in ETC:
        if (Path('/etc') / name).exists():
            out += ['--ro-bind', f'/etc/{name}', f'/etc/{name}']
    return out + ['--proc', '/proc', '--ro-bind', '/dev/null', '/proc/keys', '--ro-bind', '/dev/null', '/proc/key-users', '--dev', '/dev',
                  '--size', str(TMP_BYTES), '--tmpfs', '/tmp', '--bind', str(work), WORK, '--remount-ro', '/', '--chdir', WORK, '--',
                  '/usr/bin/python3', '-I', '-c', INSIDE, *argv]


def scoped(unit):
    """systemd-run's part: one scope of its own, with the limits, and arguments passed on as they are."""
    return [trusted(SYSTEMD_RUN), '--user', '--scope', '--quiet', '--collect', '--expand-environment=no', f'--unit={unit}',
            '-p', f'MemoryMax={MEMORY}', '-p', 'MemorySwapMax=0', '-p', f'TasksMax={TASKS}', '--']


def weight(folder):
    """Whether the folder holds more than it may: bytes, files, depth, or a part we can't look into."""
    total, count, left = 0, 0, [(folder, 0)]
    while left:
        path, depth = left.pop()
        try:
            with os.scandir(path) as found:
                for entry in found:
                    count += 1
                    try:
                        info = entry.stat(follow_symlinks=False)
                    except FileNotFoundError:
                        continue
                    total += max(info.st_size, info.st_blocks * 512)
                    if stat.S_ISDIR(info.st_mode):
                        left.append((entry.path, depth + 1))
                    if total > BYTES or count > FILES or depth >= DEPTH:
                        return True
        except FileNotFoundError:
            continue  # gone while we looked
        except OSError:
            return True
    return False


def room(folder):
    """Bytes free on the folder's disk. A file that was deleted while open still takes its space, and no walk finds it."""
    found = os.statvfs(folder)
    return found.f_bavail * found.f_frsize


class Box:
    """One folder of its own, for as many commands in a row as it takes. files: {name: bytes}."""

    def __init__(self, files=None):
        files = files or {}
        if len({folded(named(n)) for n in files}) != len(files) or len(files) > FILES or sum(map(len, files.values())) > BYTES:
            raise ValueError('too many files, or two with the same name')
        if not sys.platform.startswith('linux'):
            raise Unsafe('the box needs Linux')
        self._base = tempfile.mkdtemp(prefix='machine-box-')  # only ours to enter
        self.work = Path(self._base) / 'work'
        self._stop, self._running = threading.Event(), threading.Lock()
        try:
            self.work.mkdir(mode=0o700)
            for name, data in files.items():
                path = self.work / name
                path.parent.mkdir(parents=True, exist_ok=True)
                with open(path, 'xb') as f:
                    f.write(data)
        except BaseException:
            self.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def close(self):
        """The folder goes, whatever was made in it (parts nobody may enter, a very deep one)."""
        self.stop()
        with self._running:
            for tool in (['/usr/bin/chmod', '-R', 'u+rwX'], ['/usr/bin/rm', '-rf']):
                subprocess.run([*tool, '--', self._base], capture_output=True, stdin=subprocess.DEVNULL)

    def stop(self):
        """End the command that runs now, and take no other. From any thread."""
        self._stop.set()

    def run(self, argv, timeout):
        """argv in the box, at most `timeout` seconds, once this very box was shown to be closed. Ran, or Unsafe."""
        if not argv or not all(isinstance(a, str) and '\0' not in a for a in argv):
            raise ValueError('not a command')
        with self._running:
            if weight(self.work):
                raise Unsafe('the folder holds too much')
            return self._run(list(argv), timeout)

    def _run(self, argv, timeout):
        mark, secret = 'canary-' + secrets.token_hex(12), secrets.token_hex(24)
        unit = f'machine-box-{secrets.token_hex(8)}.scope'
        around = Path(self._base) / ('around-' + secrets.token_hex(4))
        around.mkdir(mode=0o700)
        (around / 'canary').write_text(mark)
        with socket.create_server(('127.0.0.1', 0)) as port, socket.socket(socket.AF_UNIX) as path, socket.socket(socket.AF_UNIX) as abstract:
            try:
                path.bind(str(around / 's'))
                path.listen()
                abstract.bind('\0' + mark)
                abstract.listen()
                spaces = {n: os.readlink('/proc/self/ns/' + n) for n in SPACES}
            except OSError as error:
                raise Unsafe(f'this system can’t be checked ({type(error).__name__})') from None
            given = {'spaces': spaces, 'file': str(around / 'canary'), 'home': str(Path.home()), 'port': port.getsockname()[1], 'socket': str(around / 's'),
                     'abstract': mark, 'halves': [secret[24:], secret[:24]], 'dollars': ['$MACHINE_BOX_CANARY', '${MACHINE_BOX_CANARY}']}
            line = [*scoped(unit), sys.executable, '-I', '-c', LAUNCH, str(BYTES), *bubblewrap([json.dumps(given), *argv], self.work)]
            # All that systemd-run needs to find the owner's systemd, and a canary; nothing of this service's own
            env = {k: os.environ[k] for k in ('XDG_RUNTIME_DIR', 'DBUS_SESSION_BUS_ADDRESS') if k in os.environ}
            try:
                proc = subprocess.Popen(line, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True, cwd='/',
                                        env={**env, 'MACHINE_BOX_CANARY': secret})
            except OSError as error:
                raise Unsafe(f'the box did not start ({type(error).__name__})') from None
            job = Job(proc, unit)
            try:
                job.proven(around)
            except BaseException:
                job.end()
                raise
        try:
            return job.go(self, timeout)
        finally:
            job.end()


class Job:
    """One started box: its process, its scope, and the certainty that both are over."""

    def __init__(self, proc, unit):
        self.proc, self.unit, self.group, self.ended = proc, unit, None, ''

    def proven(self, around):
        """INSIDE's answer is all "held", and the scope is ours with its limits; else Unsafe."""
        late = threading.Timer(START_SECONDS, self.kill)
        late.daemon = True
        late.start()
        try:
            first = self.proc.stdout.readline(100_000).decode('utf-8', 'replace').strip()
        finally:
            late.cancel()
        self.group = self.scope()  # known before anything is judged: what is refused is ended and seen to end as well
        try:
            said = json.loads(first)
        except ValueError:
            said = None
        if not isinstance(said, dict):
            raise Unsafe(f'the box did not start: {first[:200] or "no answer"}')
        leaks = sorted(name for name in CHECKS | set(said) if said.get(name) != 'held')
        if leaks or (around / 'canary.new').exists():
            raise Unsafe('the box is not closed: ' + ', '.join(leaks or ['write']))
        if not self.group:
            raise Unsafe('the box is not in a scope of its own')
        try:
            limits = [(self.group / name).read_text().strip() for name in ('memory.max', 'memory.swap.max', 'pids.max')]
            (self.group / 'cgroup.kill').stat()
        except OSError:
            limits = None
        if limits != [str(MEMORY), '0', str(TASKS)]:
            raise Unsafe('the box has no limits here')

    def scope(self):
        """Our own scope's folder in the kernel's tree, or None when the process isn't in it."""
        try:
            place = Path(f'/proc/{self.proc.pid}/cgroup').read_text().strip().rpartition('::')[2]
        except OSError:
            return None
        return Path('/sys/fs/cgroup' + place) if place.endswith('/' + self.unit) else None

    def go(self, box, timeout):
        """The command itself, until it ends, its time is up, it is stopped or the folder holds too much."""
        over, end, free = threading.Event(), time.monotonic() + timeout, room(box.work)

        def watch():
            while not over.wait(WATCH):
                large = weight(box.work) or free - room(box.work) > BYTES
                self.ended = 'stopped' if box._stop.is_set() else 'time' if time.monotonic() > end else 'size' if large else ''
                if self.ended:
                    return self.kill()
        watcher = threading.Thread(target=watch, daemon=True)
        kept = b''
        if box._stop.is_set():
            return Ran(None, '', 'stopped')
        try:
            self.proc.stdin.write(b'go\n')
            self.proc.stdin.close()
        except BrokenPipeError:
            pass
        watcher.start()
        try:
            while chunk := self.proc.stdout.read1(65536):
                kept = (kept + chunk)[-OUTPUT:]
            code = self.proc.wait()
        finally:
            over.set()
            watcher.join()
        self.end()
        if not self.ended and weight(box.work):
            self.ended = 'size'
        return Ran(None if self.ended else code, kept.decode('utf-8', 'replace'), self.ended)

    def kill(self):
        try:
            if self.group:
                (self.group / 'cgroup.kill').write_text('1')
        except OSError:
            pass  # the scope went by itself
        try:
            os.killpg(self.proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass

    def end(self):
        """Kill what is left and see that nothing is: Unsafe when that can't be shown."""
        self.kill()
        for pipe in (self.proc.stdin, self.proc.stdout):
            try:
                pipe.close()
            except OSError:
                pass
        try:
            self.proc.wait(EMPTY_SECONDS)
        except subprocess.TimeoutExpired:
            raise Unsafe('the box did not end') from None
        until = time.monotonic() + EMPTY_SECONDS
        while self.group:
            try:
                if 'populated 0' in (self.group / 'cgroup.events').read_text():
                    return
            except OSError:  # the scope is gone, and it only goes once empty
                return
            if time.monotonic() > until:
                raise Unsafe('the box did not end')
            time.sleep(.05)
