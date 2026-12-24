"""exec and process: shell commands, with the reach they have in OpenClaw. The gate decided on the command.

Each command runs outside the app, in a systemd unit of its own: without the app service's private /tmp and hardening
(the Gateway has none), in one memory limit all commands share (`allowance`), and tied to the app's service, so systemd
ends it and all it started when the app stops or dies. Elsewhere (a Mac, an app that is no service) leash.py holds it, with
no memory limit, as in OpenClaw there.

A stop ends a run's commands at once, and so does a run that breaks. After a normal end (`over`) only what was put in the
background on purpose goes on, as in OpenClaw: with `background`, or left running by a command that ended (`server &`). The
next run in that to-do finds it with process; `running` lists all of them, each in a unit with its own name. A run that only
reads (a routine) leaves nothing behind, and its commands always have a limit."""
from __future__ import annotations

import contextlib
import fcntl
import json
import logging
import os
import re
import secrets
import selectors
import shutil
import subprocess
import sys
import termios
import threading
import time
from pathlib import Path

import agent_jobs
from machine.engine.tools import google_changes, owner_settings, policy, skill_env

LOG = logging.getLogger(__name__)
SECONDS = 1800         # a command that names no limit of its own
WAIT = 90              # how long a call waits before it hands the command back, still running: well inside the 120 s after which the engine ends the run
QUICK = 100            # the limit of a command in a run that only reads: its call waits for the end, and the engine gives up on a silent app after 120 s
SHOWN = (8_000, 20_000)  # bytes of its output the model gets: the first and the last
KEPT = 64 << 20        # bytes of output kept in all; the rest is dropped, and said
HELD = 0.1             # what could be the start of a key waits this long for its rest
LINGERS = 0.25, 2      # what a command left running gets to end after it; the same where only waiting can tell whether it left something
AT_ONCE, IN_ALL = 16, 64  # commands going, of one to-do's session and of all
SLICE = 'app-themachine.slice'
SMALLER = f'A command here has {QUICK} s at most: ask for less at once, or say in the result what could not be read.'
NEVER = re.compile(r'PATH|LD_.*|DYLD_.*', re.I)
# $1 the shell, $2 where its exit code goes, and whether something it started is left in its unit (nothing said: can't be seen here,
# cgroups of before v2). No doubled dollar sign: systemd-run makes it one. The command comes on the input: not in the process list, not in the log
WRAP = ('IFS= read -r -d "" c; "$1" -c "$c" </dev/null; r=$?; read -r g </proc/self/cgroup; l=; '
        '{ while read -r p; do [ "$l" ] || l=none; [ "$p" = "$BASHPID" ] || l=left; done <"/sys/fs/cgroup${g#0::}/cgroup.procs"; } 2>/dev/null; echo "$r $l" >"$2"')

_known = {}               # what is found out once: systemd's version, the limit set
_lock = threading.RLock()  # over these two
_sessions = {}            # session: {id: Command}, what ran in it since its last run ended or still runs
_gone = {}                # session: when it was deleted, for a run still working in it

TOOLS = [
    {'name': 'exec', 'description': (
        f'Run a shell command on this computer. It answers when the command ends, or after {WAIT} s with a sessionId for process. Long output is cut in '
        'the middle and kept in a file. Only what you put in the background goes on after this run.'),
     'parameters': {'type': 'object', 'required': ['command'], 'properties': {
         'command': {'type': 'string'}, 'workdir': {'type': 'string', 'description': 'default: the workspace'},
         'timeoutSeconds': {'type': 'integer', 'description': f'ends the command then; default {SECONDS}, in the background none'},
         'background': {'type': 'boolean', 'description': 'answer at once, for something to keep running'}}}},
    {'name': 'process', 'description': f'Commands still running: list them, poll one (waits up to {WAIT} s for its end; gives new output), log (its last output) or kill.',
     'parameters': {'type': 'object', 'required': ['action'], 'properties': {
         'action': {'type': 'string', 'enum': ['list', 'poll', 'log', 'kill']}, 'sessionId': {'type': 'string'}}}},
]
READING = [{'name': 'exec', 'description': (  # for a run that only reads: it gets the end of each command, so it has no `process`
    f'Run a shell command on this computer that only reads. It answers when the command ends, after {QUICK} s at most. Long output is cut in '
    'the middle and kept in a file.'),
    'parameters': {'type': 'object', 'required': ['command'], 'properties': {
        'command': {'type': 'string'}, 'workdir': {'type': 'string', 'description': 'default: the workspace'},
        'timeoutSeconds': {'type': 'integer', 'description': f'ends the command then; default and most {QUICK}'}}}}]


def has(name):
    return name in ('exec', 'process')


def tools(kind, owner_choices=None):
    return READING if policy.only_reads(kind) else TOOLS


def looks(name, params):
    return name == 'process' and params.get('action') in ('list', 'poll', 'log')


def do(run, name, params):
    going = _going(run)
    return _process(run, going, params) if name == 'process' else _exec(run, going, params)


def over(run, blocked=False):
    """The run is over: what may not go on is told to end, and nobody waits for it."""
    well = not run.stopped and (getattr(run, 'done', None) or {}).get('status') == 'ok' and not _only_reads(run)
    with _lock:
        going = _sessions.get(run.session, {})
        _gone.pop(run.session, None)
        for one in list(going.values()):
            if one.busy() and (one.job != run.job or well and one.lasting()):
                continue  # an earlier run's goes on as well, also when this one is stopped
            del going[one.id]
            one.end(forget=True)
        if not going:
            _sessions.pop(run.session, None)


def ended(run, seconds=20):
    """Ends this run's commands and waits for it: whether they are gone."""
    with _lock:
        mine = [one for one in _sessions.get(run.session, {}).values() if one.job == run.job]
    for one in mine:
        one.end()
    until = time.monotonic() + seconds
    while any(one.busy() for one in mine):
        if time.monotonic() > until:
            return False
        time.sleep(0.1)
    return True


def forget(session):
    """The session is deleted: its commands end, and a run still working in it gets no new one. Never raises."""
    with _lock:
        _gone[session] = time.monotonic()
        for one in _sessions.pop(session, {}).values():
            one.end(forget=True)


def running():
    """What still runs, of every session: for the owner to see and to end (`Command.end`)."""
    with _lock:
        return [one for going in _sessions.values() for one in going.values() if one.busy()]


def _only_reads(run):
    return policy.only_reads(getattr(getattr(run, 'kind', None), 'name', None))


def _going(run):
    with _lock:
        return dict(_sessions.get(run.session, {}))


def _exec(run, going, params):
    text = params.get('command')
    if not isinstance(text, str) or not text.strip() or '\0' in text:
        raise ValueError('Which command? Give command, as text.')
    env = params.get('env') or {}
    if not isinstance(env, dict) or any(NEVER.fullmatch(str(k)) or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', str(k)) for k in env):
        raise ValueError('env sets variables by name, but not PATH, LD_* or DYLD_*: use the full path of the program in the command.')
    reads = _only_reads(run)
    if env and reads:  # git and gh start the programs some of them name; the gate judged the command alone
        raise ValueError('A run that only reads sets no variables for a command: leave env out.')
    now = owner_settings.of(run.config, getattr(run, 'way', None), skills=False)  # as it is at this moment: approvals can have come since the run began
    if now.off('exec'):
        raise ValueError('Commands are switched off in the owner’s settings, or need an approval that can’t be asked for here. Nothing was started; go on without them.')
    if sum(one.busy() for one in going.values()) >= AT_ONCE or len(running()) >= IN_ALL:
        raise ValueError('Too many commands are running already: end one with process kill first.')
    allowed = policy.load(run.config_path, run.config)
    folder = allowed.at(next((v for v in (params.get('cwd'), params.get('workdir')) if isinstance(v, str) and v), allowed.workspace))
    if not os.path.isdir(folder):
        raise ValueError(f'There is no folder {folder}: give another workdir.')
    background = params.get('background') is True and not reads
    seconds = _seconds(params, 0 if background else SECONDS)
    if reads:
        seconds = min(seconds or QUICK, QUICK)
    lent, hidden = skill_env.variables(run.config, getattr(getattr(run, 'switched', None), 'lends', ()))
    held = {} if reads else google_changes.environment(run, params)
    lent = lent if reads else google_changes.without_signin(run, params, lent)
    with _lock:
        if run.stopped or getattr(run, 'done', None) or getattr(run, 'times', {}).get('request', 0) < _gone.get(run.session, 0):
            raise ValueError('This task was stopped or has ended, so nothing was started.')
        one = Command(text, folder, {**lent, **{k: str(v) for k, v in env.items()}, **held}, seconds, run.job, background, not reads, hidden)
        _sessions.setdefault(run.session, {})[one.id] = one
    if reads:  # it ends by itself in time, five seconds to stop included; if not, it is told to and nobody waits for it
        said = one.said(seconds + 10, run)
        if one.code() is None:
            one.end()
        return said
    if background:
        return one.said(0.3, run)
    if params.get('awaitResults') is True:
        return one.said(one.seconds + 15 if one.seconds else 86_400, run)
    given = params.get('yieldMs')
    return one.said(min(given / 1000, WAIT) if isinstance(given, (int, float)) and given > 0 else WAIT, run)


def _seconds(params, usual):
    given = next((params[k] for k in ('timeoutSeconds', 'timeout') if params.get(k) is not None), usual)
    if isinstance(given, bool) or not isinstance(given, (int, float)) or given < 0:
        raise ValueError('timeoutSeconds is a number of seconds; 0 is no limit.')
    return given


def _process(run, going, params):
    action, one = params.get('action'), going.get(str(params.get('sessionId') or ''))
    if action == 'list':
        return '\n'.join(f'{i} {c.state()}: {c.text[:120]!r}' for i, c in going.items()) or 'No commands here.'
    if one is None:
        raise ValueError(f'No command {str(params.get("sessionId"))[:20]!r} here. There are: {", ".join(going) or "none"}.')
    if action == 'poll':
        return one.said(WAIT, run)
    if action == 'log':
        return one.log()
    if action in ('kill', 'remove'):
        one.end()
        return one.said(10, run)
    raise ValueError('process does list, poll, log or kill. A command takes no input: put what it asks for in the command and start it again.')


# ---------------------------------------------------------------- one command

class Command:
    def __init__(self, text, folder, env, seconds, job='', background=False, stays=True, hidden=()):
        self.id, self.text, self.seconds, self.begun = secrets.token_hex(3), text, seconds, time.monotonic()
        self.output, self.told, self.size, self.stored, self.ended, self.lock = bytearray(), 0, 0, 0, None, threading.Lock()
        self.job, self.background, self.stays = job, background, stays  # stays: it may go on after its run
        self.left = None  # once it ended: whether something it started still ran then; None: not known
        self.veil = skill_env.Veil(hidden)  # of what a skill was lent, nothing is kept or told
        self.wanted = self.late = False  # its end was asked for; it took too long
        place = _place()
        self.status, self.file, self.kept = place / f'{self.id}.exit', place / f'{self.id}.txt', False
        env = {'OPENCLAW_SHELL': 'exec', **{k: os.environ[k] for k in ('PATH', 'ASSISTANT_CONFIG', 'OPENCLAW_WORKSPACE', 'OPENCLAW_STATE_DIR', 'SHELL')
                                              if k in os.environ}, **env}
        owner = _owner()
        self.unit = f'the-machine-command-{self.id}.service' if owner else None
        shell = _shell()
        if owner:
            line = [*unit_line(self.unit, owner, folder, f'The Machine: command {self.id} of a task'), *(f'--setenv={k}' for k in env), '--',
                    shutil.which('bash') or '/bin/bash', '-c', WRAP, 'machine', shell, str(self.status)]
            order = text.encode() + b'\0'
        else:
            line = [sys.executable, '-I', str(Path(__file__).with_name('leash.py'))]
            order = json.dumps({'shell': shell, 'command': text, 'status': str(self.status)}).encode() + b'\n'
        self.proc = subprocess.Popen(line, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={**os.environ, **env},
                                     cwd=None if owner else folder, start_new_session=True)
        self.timer = threading.Timer(seconds, self._late) if seconds else None
        if self.timer:
            self.timer.daemon = True
            self.timer.start()
        threading.Thread(target=self._read, name='engine-command', daemon=True).start()
        with contextlib.suppress(OSError):
            self.proc.stdin.write(order)
            self.proc.stdin.flush()
            if owner:  # the leash holds on to its input: that is how it knows the app is there
                self.proc.stdin.close()

    def _read(self):
        """Everything it says, up to KEPT: in memory while it is short, then in a file only the owner reads. Taken and kept in
        one step (self.lock), so nobody finds a part that is off the line and not yet here (_heard)."""
        out, file, full = self.proc.stdout, None, False
        try:
            with selectors.DefaultSelector() as line:
                line.register(out, selectors.EVENT_READ)
                while True:
                    more = line.select(HELD if self.veil.held else None)
                    with self.lock:
                        part = os.read(out.fileno(), 1 << 16) if more else b''
                        self.size += len(part)
                        over = more and not part
                        part = self.veil(part, last=not part)
                        if over and not part:
                            break
                        try:
                            file = file if full else self._keep(part[:max(KEPT - self.stored, 0)], file)
                        except OSError:
                            LOG.warning('command output not kept whole')  # the disk is full: the command goes on, unheard
                            full = True
                        if over:
                            break
        finally:
            if file:
                file.close()
            with self.lock:
                out.close()
            self.proc.wait()
            if self.timer:
                self.timer.cancel()
            with contextlib.suppress(OSError, ValueError):
                self.proc.stdin.close()

    def _keep(self, part, file):
        self.stored += len(part)
        if file:
            file.write(part)
            return file
        self.output += part
        if self.stored > sum(SHOWN):
            file = open(os.open(self.file, os.O_RDWR | os.O_CREAT | os.O_EXCL, 0o600), 'wb', buffering=0)
            file.write(self.output)
            self.kept, self.output = True, bytearray()
        return file

    def _heard(self):
        """Once it ended: waits until all it had said by now is here. On a busy computer its code is known before its last words are
        read, and the model would hear that it said nothing."""
        with self.lock:
            try:
                left = int.from_bytes(fcntl.ioctl(self.proc.stdout.fileno(), termios.FIONREAD, bytes(4)), sys.byteorder)
            except (OSError, ValueError):  # closed: all of it was read
                return
            whole = self.size + left
        until = time.monotonic() + 60
        while (self.size < whole or self.veil.held) and time.monotonic() < until:
            time.sleep(0.005)

    def _part(self, begin, end):
        """These bytes of what it said, from memory or its file."""
        if not self.kept:
            return bytes(self.output[begin:end])
        with open(self.file, 'rb') as file:
            file.seek(begin)
            return file.read(end - begin)

    def code(self):
        """Its exit code once the command itself ended (what it left running may go on); None while it runs."""
        if self.ended is None:
            over = self.proc.poll() is not None  # looked at first: it writes its code just before it goes
            with contextlib.suppress(OSError, ValueError):
                told = self.status.read_text(encoding='ascii')
                if told.endswith('\n'):
                    code, *left = told.split()
                    self.left = left[0] == 'left' if left else None
                    self.ended = (int(code), time.monotonic() - self.begun)
            if self.ended is None and over:
                self.ended = (-1, time.monotonic() - self.begun)
            if self.ended:
                self.status.unlink(missing_ok=True)
        return self.ended and self.ended[0]

    def _late(self):
        if self.code() is None:  # what it left running on purpose has no limit
            self.late = True
            self.end()

    def lasting(self):
        """Whether it was put in the background on purpose: asked for, or left running by a command that ended itself."""
        return self.background or self.code() is not None

    def busy(self):
        """It runs, or something it started does. What only held it can take seconds to go on a busy computer."""
        return self.proc.poll() is None and (self.code() is None or self.left is not False)

    def state(self):
        code = self.code()
        return 'running' if code is None else f'ended ({"stopped" if code < 0 else code})'

    def said(self, wait, run):
        """What is new since the last time it was asked: when it ends, or after this many seconds."""
        until, nap = time.monotonic() + wait, 0.005
        while self.code() is None and time.monotonic() < until:
            if run.stopped:
                self.end()
                raise ValueError('This task was stopped, and the command with it.')
            time.sleep(nap)
            nap = min(nap * 1.5, 0.1)
        if self.code() is not None:
            gone = time.monotonic() + LINGERS[not self.left]
            while self.busy() and time.monotonic() < gone:
                time.sleep(0.01)
            self._heard()
        begin, self.told = self.told, self.stored
        return self._shown(begin, self.told) + self._ending()

    def log(self):
        if self.code() is not None:
            self._heard()
        return self._shown(0, self.stored) + self._ending()

    def _shown(self, begin, end):
        head, tail = SHOWN
        with self.lock:
            if end - begin > head + tail:
                text = '\n'.join((self._part(begin, begin + head).decode('utf-8', 'ignore'),
                                  f'[{end - begin - head - tail} bytes left out here. All of it: {self.file}]',
                                  self._part(end - tail, end).decode('utf-8', 'ignore')))
            else:
                text = self._part(begin, end).decode('utf-8', 'replace')
        if self.size > KEPT:
            text += f'\n[It wrote more than {KEPT >> 20} MB; the rest is not kept.]'
        return text or ('(nothing new)' if begin else '(no output)')

    def _ending(self):
        code = self.code()
        if code is None and not self.stays:
            return f'\n[It did not end in its {self.seconds:g} s and is being stopped. {SMALLER}]'
        if code is None:
            limit = '; it goes on after this run' if self.background and self.stays else ''
            limit += f'; it is ended after {self.seconds:g} s' if self.seconds else ''
            return f'\n[Still running after {time.monotonic() - self.begun:.0f} s{limit}. sessionId {self.id}: process poll waits for it, kill ends it.]'
        if code < 0 or code in (137, 143):
            if self.late and not self.stays:
                return f'\n[Ended: it took longer than its {self.seconds:g} s. {SMALLER}]'
            if self.late:
                return f'\n[Ended: it took longer than its {self.seconds:g} s. Check what it did before doing it again; timeoutSeconds gives more.]'
            if self.wanted:
                return '\n[Ended, as asked.]'
            most = f', most likely for using over {allowance()[0] >> 20} MB of memory (all commands together)' if self.unit else ''
            return f'\n[Something ended it before it was done{most}. Check what it did, then try it in smaller parts.]'
        left = '' if not self.busy() else (
            f'\n[Something it started still runs, and goes on after this run: sessionId {self.id}.]' if self.stays else '\n[Something it started still runs; it ends with this run.]')
        return (f'\n[exit {code}]' if code else '') + left

    def end(self, forget=False):
        """Asks for its end and returns at once: it and all it started get 5 s to stop by themselves. forget: its output goes too."""
        self.wanted = True
        threading.Thread(target=self._end, args=(forget,), name='engine-command-end', daemon=True).start()

    def _end(self, forget):
        for _ in range(60):  # asked again while it is there: a unit that is still starting can't be stopped yet
            if not self.busy():
                break
            with contextlib.suppress(OSError, ValueError, subprocess.SubprocessError):
                if self.unit:
                    subprocess.run(['systemctl', '--user', 'stop', '--no-block', self.unit], capture_output=True, timeout=30)
                else:
                    self.proc.stdin.close()
            with contextlib.suppress(subprocess.TimeoutExpired):
                self.proc.wait(0.25)
        if forget:
            for path in (self.file, self.status):
                with contextlib.suppress(OSError):
                    path.unlink(missing_ok=True)


# ---------------------------------------------------------------- where it runs

def _owner():
    """The app's own service, for a command to end with; None where systemd can't hold it."""
    return agent_jobs.own_unit() if agent_jobs.can_detach() else None


def unit_line(unit, owner, folder, about='The Machine: a file of a task'):
    """systemd-run's part: a unit of its own that ends with the app's service, in the memory all commands share."""
    _limit()
    return ['systemd-run', '--user', '--quiet', '--collect', '--pipe', '--wait', f'--unit={unit}', f'--description={about}', '--service-type=exec',
            f'--slice={SLICE}', f'--working-directory={folder}', *(f'--property={p}' for p in (
                f'BindsTo={owner}', f'After={owner}', 'KillMode=control-group', 'TimeoutStopSec=5', 'LimitCORE=0', 'OOMScoreAdjust=800',
                *(['ExitType=cgroup'] if _systemd() >= 250 else [])))]


def _shell():
    """The owner's shell when it reads commands as they are written for bash; else bash."""
    own = os.environ.get('SHELL') or ''
    return own if own.rsplit('/', 1)[-1] in ('bash', 'zsh') and os.access(own, os.X_OK) else shutil.which('bash') or '/bin/sh'


def _place():
    """Where long output waits: only the owner's, outside backups; what a run left there is gone a day later."""
    place = Path(os.environ.get('XDG_CACHE_HOME') or Path.home() / '.cache') / 'the-machine-commands'
    place.mkdir(mode=0o700, parents=True, exist_ok=True)
    there = {i for going in _sessions.values() for i in going}
    for old in place.iterdir():
        with contextlib.suppress(OSError):
            if old.stem not in there and time.time() - old.stat().st_mtime > 86_400:
                old.unlink()
    return place


def allowance(total=None):
    """(memory, swap) in bytes for all commands together, never under what OpenClaw gives them: its own sum (docs/tools/exec.md),
    with 1.5 GB for the Gateway, which really takes 2 GB or more."""
    total = total or os.sysconf('SC_PAGE_SIZE') * os.sysconf('SC_PHYS_PAGES')
    gateway, least = 1536 << 20, 256 << 20
    return max(min(total // 4, (total - gateway) // 2), total - max(least, total // 8) - max(total // 8, gateway * 3 // 2), least), total // 4




def _systemd():
    if 'version' not in _known:
        said = subprocess.run(['systemctl', '--version'], capture_output=True, text=True, timeout=10).stdout
        _known['version'] = int((re.search(r'\d+', said) or [0])[0])
    return _known['version']


def _limit():
    """The one limit all commands share, on their slice: once for each start of the app (it is gone after a reboot)."""
    if 'limit' not in _known:
        memory, swap = allowance()
        done = subprocess.run(['systemctl', '--user', 'set-property', '--runtime', SLICE, f'MemoryMax={memory}', f'MemorySwapMax={swap}'],
                              capture_output=True, timeout=30)
        if done.returncode == 0:
            _known['limit'] = True
