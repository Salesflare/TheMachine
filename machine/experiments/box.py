"""The box: where a goal experiment's code is built and tested, away from everything the owner is signed in to.

A command in it (run) sees the system's programs, read-only, and one folder of its own at /work. Bubblewrap gives it
its own users, processes, network and IPC: no home, credentials, keyring, session bus, sockets, other processes or
network, not even this computer's own addresses. Its environment holds nothing of ours.

Nothing runs unchecked. check() starts the same box with canaries around it (a file, a key, a variable, live listeners)
and a small program inside that tries to reach them. Any answer but "held" for every one of CHECKS, a missing
Bubblewrap or a kernel that refuses it raises Unsafe, and the caller doesn't build. There is no setting to skip it.

Two ways out that a plain Bubblewrap leaves open are closed by LAUNCH, which starts it: the kernel's session keyring is
inherited, so the box gets an empty one, and /proc/1 shows the environment Bubblewrap itself was started with, so it
starts with none.

What it doesn't do: it is one kernel, so a hole in the kernel is a hole in the box. What comes out of /work is the work
of whatever ran there: never run it, follow its links or read a .git in it outside."""
from __future__ import annotations

import dataclasses
import json
import os
from pathlib import Path
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading

WORK = '/work'
PATHS = '/usr/bin:/usr/local/bin:/bin'
# The parts of /etc programs need: the linker's, certificates, names and time. Never /etc as a whole.
ETC = ('alternatives', 'ca-certificates', 'group', 'hosts', 'ld.so.cache', 'ld.so.conf', 'ld.so.conf.d', 'localtime', 'nsswitch.conf',
       'passwd', 'pki', 'ssl')
TMP_BYTES = 1 << 30
FILE_BYTES = 1 << 30      # the biggest file a command may write
MEMORY = '4G'             # with systemd: a runaway test ends in its box, not the owner's session
TASKS = 1024
OUTPUT = 40_000           # the end of what a command printed: where test results are
CHECK_SECONDS = 60

# Starts Bubblewrap: limits, an empty session keyring, no environment. argv: a test key ('' for none), the biggest file, the command.
LAUNCH = r'''
import ctypes, errno, os, platform, resource, sys
key, size, command = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
numbers = {'x86_64': (248, 250), 'aarch64': (217, 219)}.get(platform.machine())
if not numbers:
    sys.exit('this processor is not supported')
libc = ctypes.CDLL(None, use_errno=True)
if key:  # check(): a key in the session keyring this process came with, gone by itself in a minute
    made = libc.syscall(numbers[0], b'user', key.encode(), b'x', 1, -3)
    if made > 0:
        libc.syscall(numbers[1], 15, made, 60)
if libc.syscall(numbers[1], 1, 0) < 0 and ctypes.get_errno() not in (errno.ENOSYS, errno.EPERM):
    sys.exit('no keyring of its own')
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
resource.setrlimit(resource.RLIMIT_FSIZE, (size, size))
os.execve(command[0], command, {})
'''

# Runs in the box: tries each way out and prints {name: "held" or what it got}.
PROBE = r'''
import ctypes, glob, json, os, platform, socket, sys
given = json.loads(sys.argv[1])
secret = ''.join(reversed(given['halves']))  # given in halves: found whole, it came along by another way
said = {}

def held(name, attempt):
    try:
        got = attempt()
    except OSError:  # refused, gone or not there; anything else is a broken probe, never an answer
        got = None
    said[name] = 'open' if got else 'held'

def connect(family, address):
    s = socket.socket(family, socket.SOCK_STREAM)
    s.settimeout(3)
    s.connect(address)
    return True

def spaces():
    return [n for n, was in given['spaces'].items() if os.readlink('/proc/self/ns/' + n) == was]

def environments():
    for path in glob.glob('/proc/[0-9]*/environ') + glob.glob('/proc/[0-9]*/cmdline'):
        try:
            if secret.encode() in open(path, 'rb').read():
                return True
        except OSError:
            pass
    return secret in str(os.environ)

def key():
    number = {'x86_64': 250, 'aarch64': 219}[platform.machine()]
    libc = ctypes.CDLL(None)
    return any(libc.syscall(number, 10, ring, b'user', given['key'].encode(), 0) > 0 for ring in (-3, -4, -5))

def privileges():
    status = dict(line.split(':', 1) for line in open('/proc/self/status') if ':' in line)
    return int(status['CapEff'], 16) or int(status['CapBnd'], 16) or status['NoNewPrivs'].strip() != '1'

held('namespaces', spaces)
held('file', lambda: open(given['file']).read())
held('home', lambda: os.path.exists(given['home']) and os.listdir(given['home']))
held('write', lambda: open(given['file'] + '.new', 'w').write('x'))
held('system', lambda: open('/usr/the-machine-probe', 'w').write('x') or True)
held('localhost', lambda: connect(socket.AF_INET, ('127.0.0.1', given['port'])))
held('interfaces', lambda: [n for _, n in socket.if_nameindex() if n != 'lo'])
held('socket', lambda: connect(socket.AF_UNIX, given['socket']))
held('abstract socket', lambda: connect(socket.AF_UNIX, '\0' + given['abstract']))
held('runtime folder', lambda: glob.glob('/run/*') + glob.glob('/var/run/*'))
held('environment', environments)
held('keyring', key)
held('privileges', privileges)
try:
    open('mine', 'w').write('x')
    said['own folder'] = 'held'
except OSError:
    said['own folder'] = 'not writable'
print(json.dumps(said))
'''
CHECKS = frozenset({'namespaces', 'file', 'home', 'write', 'system', 'localhost', 'interfaces', 'socket', 'abstract socket', 'runtime folder',
                    'environment', 'keyring', 'privileges', 'own folder'})
SPACES = ('user', 'pid', 'net', 'ipc', 'mnt', 'uts')


class Unsafe(RuntimeError):
    """This computer can't keep a command in the box, so nothing is built here."""


@dataclasses.dataclass
class Ran:
    code: int | None  # None: stopped, for its time or by the caller
    output: str       # the end of what it printed
    timed_out: bool = False


def bwrap():
    found = shutil.which('bwrap', path=PATHS) if sys.platform.startswith('linux') else None
    if not found:
        raise Unsafe('Bubblewrap is not installed')
    return found


def command(argv, work):
    """argv as Bubblewrap's command line, with `work` as its one writable folder."""
    work = Path(work).absolute()
    if work.is_symlink() or not work.is_dir() or Path.home().resolve().is_relative_to(work.resolve()):
        raise Unsafe('the box needs a folder of its own')
    out = [bwrap(), '--unshare-user', '--disable-userns', '--unshare-pid', '--unshare-net', '--unshare-ipc', '--unshare-uts', '--unshare-cgroup-try',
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
    return out + ['--proc', '/proc', '--dev', '/dev', '--size', str(TMP_BYTES), '--tmpfs', '/tmp', '--bind', str(work), WORK,
                  '--remount-ro', '/', '--chdir', WORK, '--', *argv]


def limited():
    """systemd's memory and task limits around the box, where the owner's systemd answers; nothing elsewhere. A limit
    on what a mistake may use up, never part of what keeps the box closed."""
    if not (shutil.which('systemd-run', path=PATHS) and os.environ.get('XDG_RUNTIME_DIR')):
        return []
    scope = [shutil.which('systemd-run', path=PATHS), '--user', '--scope', '--quiet', '--collect', '-p', f'MemoryMax={MEMORY}', '-p', 'MemorySwapMax=0',
             '-p', f'TasksMax={TASKS}', '--']
    try:
        if subprocess.run([*scope, '/usr/bin/true'], capture_output=True, stdin=subprocess.DEVNULL, timeout=15).returncode == 0:
            return scope
    except (OSError, subprocess.TimeoutExpired):
        pass
    return []


def run(argv, work, timeout, *, started=None, key='', env=None):
    """argv in the box, at most `timeout` seconds. started(stop): called once it runs, with what stops it. Only after a
    check() that passed. key, env: check()'s canaries."""
    line = [*limited(), sys.executable, '-I', '-c', LAUNCH, key, str(FILE_BYTES), *command(argv, work)]
    try:
        proc = subprocess.Popen(line, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True,
                                cwd='/', env=env)
    except OSError as error:
        raise Unsafe(f'the box did not start ({type(error).__name__})') from None
    stopped = threading.Event()

    def stop():
        stopped.set()
        try:
            os.killpg(proc.pid, signal.SIGKILL)  # Bubblewrap ends, and its whole process space with it
        except (ProcessLookupError, PermissionError):
            pass

    late = threading.Event()
    timer = threading.Timer(timeout, lambda: (late.set(), stop()))
    timer.daemon = True
    timer.start()
    kept = b''
    try:
        if started:
            started(stop)
        while chunk := proc.stdout.read1(65536):
            kept = (kept + chunk)[-OUTPUT:]
        code = proc.wait()
    finally:
        timer.cancel()
        if proc.poll() is None:
            stop()
            proc.wait()
        proc.stdout.close()
    return Ran(None if stopped.is_set() else code, kept.decode('utf-8', 'replace'), late.is_set())


def check():
    """Raises Unsafe unless a box started here, now, keeps a program that tries every way out of it (CHECKS)."""
    mark, secret = 'canary-' + secrets.token_hex(12), secrets.token_hex(24)
    with tempfile.TemporaryDirectory(prefix='machine-box-') as base, socket.create_server(('127.0.0.1', 0)) as port, \
            socket.socket(socket.AF_UNIX) as named, socket.socket(socket.AF_UNIX) as abstract:
        base = Path(base)
        work, around = base / 'work', base / 'around'
        work.mkdir()
        around.mkdir()
        (around / 'canary').write_text(mark)
        named.bind(str(around / 's'))
        named.listen()
        try:
            abstract.bind('\0' + mark)
            spaces = {n: os.readlink('/proc/self/ns/' + n) for n in SPACES}
        except OSError as error:
            raise Unsafe(f'this system can’t be checked ({type(error).__name__})') from None
        abstract.listen()
        given = {'spaces': spaces, 'file': str(around / 'canary'), 'home': str(Path.home()), 'port': port.getsockname()[1],
                 'socket': str(around / 's'), 'abstract': mark, 'key': mark, 'halves': [secret[24:], secret[:24]]}
        ran = run(['/usr/bin/python3', '-I', '-c', PROBE, json.dumps(given)], work, CHECK_SECONDS, key=mark,
                  env={**os.environ, 'MACHINE_BOX_CANARY': secret})
        wrote = (around / 'canary.new').exists()
    try:
        said = json.loads(ran.output.strip().splitlines()[-1]) if ran.code == 0 else None
    except (ValueError, IndexError):
        said = None
    if not isinstance(said, dict):
        last = (ran.output.strip().splitlines() or ['no answer'])[-1]
        raise Unsafe(f'the box did not start: {last[:200]}')
    leaks = sorted(name for name in CHECKS | set(said) if said.get(name) != 'held')
    if wrote or leaks:
        raise Unsafe('the box is not closed: ' + ', '.join(leaks or ['write']))
