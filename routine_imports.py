"""OpenClaw jobs as routine suggestions (docs/help/routines.md): read-only.

Someone who used OpenClaw's own scheduled jobs before The Machine has work on a rhythm there already. This reads those
jobs from OpenClaw's state database (read whole by open_state, never written, no file left next to it) so each one that fits can come back as a routine
suggestion with a real preview run (machine/app/routines.py). Only jobs that are on, that run a model turn and that run at most
once a day qualify; OpenClaw's own upkeep (jobs a plugin manages, the heartbeat) never does. What a job's prompt says,
including corrections added to it later, is the run's to read and fold into one definition.

A job that runs a script comes with it as the routine's Get data step (machine/routines/core.py steps): one whose prompt says to run
exactly a command ("Run exactly: python3 …"), or one that reads what a separate command job collected before it (a
collector and model pair: its prompt names the command job by id or name). A command with a token-like argument never
comes along.

Nothing here changes OpenClaw. Turning an old job off happens only on the owner's tap (openclaw-cron-off.mjs)."""
import atexit
import contextlib
import datetime as dt
import json
import os
import re
import shlex
import shutil
import sqlite3
import tempfile
import threading
import time
from pathlib import Path

from machine.todos import recurring

PROMPT_MAX = 12000  # what a run sees of a job's prompt: its start and its end, where later corrections go
# Token-like strings never reach a run: keys, bearer tokens, long opaque strings
TOKEN = re.compile(r'\b(?:sk|pk|rk|ghp|gho|github_pat|xox[a-z])[-_][A-Za-z0-9_-]{8,}|Bearer\s+\S+|\b[A-Za-z0-9_\-+/=]{40,}', re.I)
DAY_MS = 86_400_000
# "Run exactly: python3 /path/x.py", "Run exactly once: …", "Run exactly this command from `/dir` using exec: …", "Run via exec: `…`"
RUN_EXACTLY = re.compile(r'\bRun (?:exactly|via exec)\b[^:\n]{0,120}:\s*`?((?:python3?|node|bash|sh)\s+[^\s`]+(?:\s+-{1,2}[\w-]+(?:[= ](?!-)[^\s`]+)?)*)`?')
WORKDIR = re.compile(r'(?:Working directory:\s*|\bfrom\s+)`?(/[^\s`]+|~[^\s`]*)`?')


def state_path(config):
    """OpenClaw's state database: the config's openclaw_state, else under OPENCLAW_STATE_DIR or ~/.openclaw."""
    if config.get('openclaw_state'):
        return Path(config['openclaw_state']).expanduser()
    root = os.environ.get('OPENCLAW_STATE_DIR', '').strip()
    return (Path(root).expanduser() if root else Path.home() / '.openclaw') / 'state/openclaw.sqlite'


class Unsteady(sqlite3.OperationalError):
    """OpenClaw's state database kept changing while it was copied: nothing is read this time."""


COPY_TRIES = 3


def _wal_mode(path):
    """Whether the database file says WAL (header bytes 18 and 19 are 2)."""
    try:
        with open(path, 'rb') as f:
            head = f.read(20)
    except OSError:  # not there: the read-only open says so, as an sqlite3 error
        return False
    return len(head) == 20 and head[18] == 2 and head[19] == 2


def _still(path):
    st = os.stat(path)
    return st.st_size, st.st_mtime_ns


COPY_KEEP_SECONDS = 5  # one copy serves the reads of one request (a view asks once per routine), then it goes
COPY_PREFIX = 'openclaw-state-'  # + this process's id + '-': a folder whose process is gone is a leftover
_COPIES = {}           # source path -> the _Copy kept for it
_COPIES_LOCK = threading.Lock()
_swept = False


class _Copy:
    """A private copy of the state database (credential tables included): deleted once let go and no read uses it."""

    def __init__(self, signature, folder):
        self.signature, self.folder, self.made, self.users, self.retired = signature, folder, time.monotonic(), 0, False

    def file(self):
        return self.folder / 'state.sqlite'


def _signature(path):
    """The source's size and time, and its -wal's when there is one."""
    wal = Path(f'{path}-wal')
    return _still(path), (_still(wal) if wal.exists() else None)


def _retire(copy):
    """Let a copy go: it is deleted now, or by the last read still using it (_release). Call with _COPIES_LOCK held."""
    for path, kept in list(_COPIES.items()):
        if kept is copy:
            del _COPIES[path]
    copy.retired = True
    if copy.users == 0:
        shutil.rmtree(copy.folder, ignore_errors=True)


def _expire(copy):
    with _COPIES_LOCK:
        _retire(copy)


def _release(copy):
    with _COPIES_LOCK:
        copy.users -= 1
        if copy.retired and copy.users == 0:
            shutil.rmtree(copy.folder, ignore_errors=True)


@atexit.register
def _drop_all():
    with _COPIES_LOCK:
        for copy in list(_COPIES.values()):
            _retire(copy)


def sweep(root=None):
    """Delete copies a killed process left (COPY_PREFIX, this user's, their process gone). Returns how many."""
    root = Path(root or tempfile.gettempdir())
    gone = 0
    for folder in root.glob(COPY_PREFIX + '*'):
        pid = folder.name[len(COPY_PREFIX):].split('-', 1)[0]
        try:
            if not pid.isdigit() or not folder.is_dir() or folder.is_symlink() or \
                    (hasattr(os, 'getuid') and folder.lstat().st_uid != os.getuid()):
                continue
            if int(pid) == os.getpid():
                continue  # this process's own: kept or deleted by it
            os.kill(int(pid), 0)
            continue  # its process is running: its copy is in use
        except ProcessLookupError:
            pass
        except (OSError, ValueError):
            continue  # not ours to judge (another user's process, say)
        shutil.rmtree(folder, ignore_errors=True)
        gone += 1
    return gone


def _acquire(path):
    """The copy to read, counted as in use until _release: the kept one while the source is unchanged and it is
    younger than COPY_KEEP_SECONDS, else a new one, the source the same before and after (up to COPY_TRIES times)."""
    global _swept
    if not _swept:  # this process's first copy: a killed process's leftovers go first
        _swept = True
        with contextlib.suppress(OSError):
            sweep()
    try:
        now = _signature(path)
    except OSError:
        now = None
    with _COPIES_LOCK:
        kept = _COPIES.get(path)
        if kept and kept.signature == now and time.monotonic() - kept.made < COPY_KEEP_SECONDS:
            kept.users += 1
            return kept
        if kept:
            _retire(kept)
    folder = Path(tempfile.mkdtemp(prefix=f'{COPY_PREFIX}{os.getpid()}-'))  # 0700: this user's only
    for _ in range(COPY_TRIES):
        try:
            before = _signature(path)
            shutil.copyfile(path, folder / 'state.sqlite')
            if before[1] is not None:
                shutil.copyfile(f'{path}-wal', folder / 'state.sqlite-wal')
            elif (folder / 'state.sqlite-wal').exists():
                (folder / 'state.sqlite-wal').unlink()
            steady = _signature(path) == before
        except OSError:
            steady = False
        if steady:
            copy = _Copy(before, folder)
            copy.users = 1
            with _COPIES_LOCK:
                if path in _COPIES:  # another read made one meanwhile
                    _retire(_COPIES[path])
                _COPIES[path] = copy
            timer = threading.Timer(COPY_KEEP_SECONDS, _expire, (copy,))
            timer.daemon = True
            timer.start()
            return copy
    shutil.rmtree(folder, ignore_errors=True)
    raise Unsteady  # an internal state, never shown: the caller reads nothing this time


@contextlib.contextmanager
def open_state(path, timeout=2):
    """OpenClaw's state database, read-only, whole, and leaving no file in its folder. A connection inside one read
    transaction, so every query in it sees the same moment.

    - A rollback-journal database, or a WAL one whose -wal and -shm are both there (OpenClaw running, keeping those
      files itself): mode=ro. A reader holds SQLite's shared lock, so a write in progress is never half seen, and a hot
      journal left by a crash makes the read fail rather than read the half-written pages.
    - A WAL database missing its -wal (OpenClaw stopped) or its -shm (a crash): even mode=ro would make the missing file
      next to it, and immutable=1 reads torn pages if OpenClaw starts writing. It is copied, with its -wal, to a private
      temporary folder instead, the source's size and time the same before and after the copy (up to COPY_TRIES
      times), and the copy opened normally. One copy serves every read while the source stays the same, for
      COPY_KEEP_SECONDS at most (the Routines view asks once per routine); it is deleted after, never while a read
      still uses it, and a killed process's leftover is swept by the next one (sweep). Never still enough: Unsteady
      (an sqlite3.OperationalError), and nothing is read this time."""
    path = Path(path).absolute()
    live = not _wal_mode(path) or (Path(f'{path}-wal').exists() and Path(f'{path}-shm').exists())
    copy = None if live else _acquire(path)
    try:
        with contextlib.closing(sqlite3.connect(f'{path.as_uri()}?mode=ro' if live else str(copy.file()), uri=live, timeout=timeout)) as db:
            db.execute('BEGIN')  # one read transaction: the shared lock is taken by the first query and kept to the end
            yield db
    finally:
        if copy:
            _release(copy)


def scrub(text):
    return TOKEN.sub('[removed]', str(text or ''))


def prompt_of(job):
    """A job's prompt for the run, token-like strings removed; a long one keeps its start and its end."""
    payload = job.get('payload') or {}
    text = scrub(' '.join(str(payload.get('message') or payload.get('text') or payload.get('prompt') or '').split()))
    if len(text) > PROMPT_MAX:
        text = text[:PROMPT_MAX // 3] + ' […] ' + text[-(PROMPT_MAX * 2 // 3):]
    return text


def safe_command(argv):
    """An OpenClaw command as one line for Get data, or None when an argument looks like a key or token (a path is fine)."""
    argv = [str(a) for a in argv or []]
    if not argv or any(not re.fullmatch(r'[\w./~:=@,+-]+', a) and TOKEN.search(a) or
                       '/' not in a and TOKEN.search(a) for a in argv):
        return None
    return shlex.join(argv)[:1000]


def script_of(message):
    """Get data from a job's raw prompt that says to run exactly a command, else None."""
    m = RUN_EXACTLY.search(str(message or ''))
    if not m:
        return None
    try:
        command = safe_command(shlex.split(m.group(1)))
    except ValueError:
        return None
    if not command:
        return None
    where = WORKDIR.search(str(message))
    return {'command': command, **({'cwd': where.group(1)} if where else {}), 'timeout': 300}


def _collector(message, commands):
    """The command job a model job reads the output of (named by its id's start or its name), as Get data."""
    text = str(message or '')
    for c in commands:
        if c['id'][:8] in text or (len(c['name']) >= 6 and c['name'] in text):
            command = safe_command(c['argv'])
            if command:
                return {'command': command, **({'cwd': c['cwd']} if c['cwd'] else {}), 'timeout': c['timeout']}
    return None


_CRON_DAYS = {'sun': '0', 'mon': '1', 'tue': '2', 'wed': '3', 'thu': '4', 'fri': '5', 'sat': '6'}


def _dow(field):
    """Cron's days of the week as Python weekdays (Monday 0), numbers or names (MON-FRI), or None when it isn't a plain list
    or range."""
    days = set()
    field = re.sub(r'[a-z]+', lambda m: _CRON_DAYS.get(m[0][:3], 'x'), field.lower())
    for part in field.split(','):
        m = re.fullmatch(r'(\d)(?:-(\d))?', part)
        if not m:
            return None
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if a > b or b > 7:
            return None
        days |= {(d - 1) % 7 for d in range(a, b + 1)}
    return days


def _hours_apart(fields):
    """Hours between two runs of "0 * * * *" or "30 */3 * * *", or None."""
    m = re.fullmatch(r'\*(?:/(\d{1,2}))?', fields[1])
    n = int(m[1] or 1) if m else 0
    return n if fields[0].isdigit() and fields[2:] == ['*', '*', '*'] and 1 <= n <= 12 and 24 % n == 0 else None


def rhythm(schedule, today, tz=None, own=False):
    """A job's schedule as a routine's rhythm: (rule, anchor, at), or None when it runs more than once a day or in a
    way a routine can't. Two days a week becomes weekly on the first; three or more weekdays become weekdays. own: a job
    one of our runs made, taken over as it is: only a rhythm a routine has exactly, every few hours too."""
    schedule = schedule or {}
    if schedule.get('kind') == 'cron':
        fields = str(schedule.get('expr') or '').split()
        if len(fields) == 6 and fields[0] in ('0', '00'):  # with seconds first
            fields = fields[1:]
        if own and len(fields) == 5 and _hours_apart(fields):
            return {'unit': 'hour', 'n': _hours_apart(fields)}, today, f'00:{int(fields[0]):02d}'
        every = re.fullmatch(r'\*/([2346])', fields[3]) if len(fields) == 5 else None
        if every and fields[0].isdigit() and fields[1].isdigit() and fields[2].isdigit() and fields[4] == '*' and 1 <= int(fields[2]) <= 28 \
                and int(fields[0]) <= 59 and int(fields[1]) <= 23:  # every 3 months: from January, as cron counts
            rule, day = {'unit': 'month', 'n': int(every[1])}, today.replace(day=int(fields[2]))
            while day < today or (day.month - 1) % rule['n']:
                day = (day.replace(day=1) + dt.timedelta(days=32)).replace(day=int(fields[2]))
            return rule, day, f'{int(fields[1]):02d}:{int(fields[0]):02d}'
        if len(fields) != 5 or not fields[0].isdigit() or not fields[1].isdigit() or fields[3] != '*':
            return None
        minute, hour, dom, dow = int(fields[0]), int(fields[1]), fields[2], fields[4]
        if minute > 59 or hour > 23:
            return None
        at = f'{hour:02d}:{minute:02d}'
        if dom == '*' and dow == '*':
            rule = {'unit': 'day', 'n': 1}
            return rule, recurring.anchor_for(rule, today), at
        if dom == '*':
            nth = re.fullmatch(r'(\w+)#([1-4])|(\w+)#?L', dow, re.I)  # the first Monday (MON#1), the last Friday (FRIL)
            if nth and (one := _dow(nth[1] or nth[3])) and len(one) == 1:
                rule = {'unit': 'month', 'n': 1, 'nth': int(nth[2]) if nth[2] else -1}
                return rule, recurring.anchor_for(rule, today, weekday=min(one), nth=rule['nth']), at
            days = _dow(dow)
            if not days or (own and len(days) not in (1, 7) and days != {0, 1, 2, 3, 4}):
                return None
            if len(days) == 7:
                rule = {'unit': 'day', 'n': 1}
                return rule, recurring.anchor_for(rule, today), at
            if len(days) >= 3 and days <= {0, 1, 2, 3, 4}:
                rule = {'unit': 'weekday', 'n': 1}
                return rule, recurring.anchor_for(rule, today), at
            if len(days) >= 3:
                return None
            rule = {'unit': 'week', 'n': 1}
            return rule, recurring.anchor_for(rule, today, weekday=min(days)), at
        if dow == '*' and dom.isdigit() and 1 <= int(dom) <= 31:
            rule = {'unit': 'month', 'n': 1}
            return rule, recurring.anchor_for(rule, today, monthday=int(dom)), at
        return None
    if schedule.get('kind') == 'every':
        every, anchor_ms = schedule.get('everyMs'), schedule.get('anchorMs') or 0
        if own and isinstance(every, int) and every % 3_600_000 == 0 and 1 <= every // 3_600_000 <= 12 and 24 % (every // 3_600_000) == 0:
            start = dt.datetime.fromtimestamp(anchor_ms / 1000, tz or dt.timezone.utc)
            return {'unit': 'hour', 'n': every // 3_600_000}, today, start.strftime('%H:%M')
        if not isinstance(every, int) or every < DAY_MS or every % DAY_MS:
            return None
        days = every // DAY_MS
        if days % 7 == 0 and days // 7 <= recurring.N_MAX:
            rule = {'unit': 'week', 'n': days // 7}
        elif days <= recurring.N_MAX:
            rule = {'unit': 'day', 'n': days}
        elif round(days / 30.44) <= recurring.N_MAX:
            rule = {'unit': 'month', 'n': max(1, round(days / 30.44))}
        else:
            return None
        start = dt.datetime.fromtimestamp(anchor_ms / 1000, tz or dt.timezone.utc)
        step = dt.timedelta(milliseconds=every)
        now = dt.datetime.combine(today, dt.time(), start.tzinfo)
        if start < now:
            start += step * -(-(now - start) // step)  # its next time from today on
        if rule['unit'] == 'month':
            anchor = recurring.anchor_for(rule, start.date(), monthday=start.day)
        else:
            anchor = start.date()
        return rule, anchor, start.strftime('%H:%M')
    return None


def jobs(config, today, tz=None, strict=False, own=False):
    """The OpenClaw jobs that could be routines, in OpenClaw's own order: [{'id', 'name', 'prompt', 'rule', 'anchor',
    'at'}]. Empty when there is no OpenClaw state to read; strict: a state database that could not be read raises
    instead (sqlite3.Error), so a caller can tell it from one without such jobs. own: rhythms as they are (rhythm)."""
    path = state_path(config)
    if not path.is_file():
        return []
    try:
        with open_state(path) as db:
            rows = db.execute("SELECT job_id,name,description,job_json FROM cron_jobs WHERE enabled=1 AND payload_kind='agentTurn' "
                              'ORDER BY sort_order').fetchall()
            commands = db.execute("SELECT job_id,name,job_json FROM cron_jobs WHERE enabled=1 AND payload_kind='command'").fetchall()
    except sqlite3.Error:
        if strict:
            raise
        return []
    collectors = []
    for job_id, name, job_json in commands:
        try:
            payload = json.loads(job_json or '{}').get('payload') or {}
        except ValueError:
            continue
        if isinstance(payload.get('argv'), list) and len(str(job_id or '')) >= 8:
            timeout = payload.get('timeoutSeconds')
            collectors.append({'id': str(job_id), 'name': str(name or ''), 'argv': payload['argv'], 'cwd': str(payload.get('cwd') or ''),
                               'timeout': min(int(timeout), 600) if isinstance(timeout, int) and timeout > 0 else 300})
    out = []
    for job_id, name, description, job_json in rows:
        about = str(description or '')
        if about.startswith('[managed-by=') or re.search(r'\bINACTIVE\b', about):
            continue  # a plugin's own upkeep, or a job its owner marked as no longer in use
        try:
            job = json.loads(job_json or '{}')
        except ValueError:
            continue
        got = rhythm(job.get('schedule'), today, tz, own)
        prompt = prompt_of(job)
        if not got or len(prompt) < 20 or not re.fullmatch(r'[A-Za-z0-9-]{8,64}', str(job_id or '')):
            continue
        rule, anchor, at = got
        raw = (job.get('payload') or {}).get('message') or ''
        get = script_of(raw) or _collector(raw, collectors)
        out.append({'id': job_id, 'name': scrub(' '.join(str(name or '').split()))[:120], 'prompt': prompt,
                    'rule': rule, 'anchor': anchor, 'at': at, **({'steps': {'get': get}} if get else {})})
    return out


def still_on(config, job_id):
    """Whether an OpenClaw job is still there and on (read-only)."""
    path = state_path(config)
    try:
        with open_state(path) as db:
            row = db.execute('SELECT enabled FROM cron_jobs WHERE job_id=?', (str(job_id),)).fetchone()
    except sqlite3.Error:
        return False
    return bool(row and row[0])
