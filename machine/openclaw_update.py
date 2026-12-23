"""OpenClaw's own update, as the owner: `python3 -m machine.openclaw_update update|back|settle|tidy`.

The hosting agent runs it on a hosted Machine (agent/parts/56_openclaw.py in the cloud repo) after the checks only root
can do: the pinned checksum, Node.js, a running backup, running turns. It stops the app and Chrome (with a marker saying
so) and starts them again afterwards; this command does the rest and always ends on one of the two: the new OpenClaw
running healthy, or the one from before back with its databases and config. Never half. On a self-hosted Machine the
owner runs the same command; what the agent does there, it does itself (pause, PAUSED).

- update: a run an earlier update left open is closed first (leftovers). OpenClaw's running work gets DRAIN seconds to
  finish (with keep_chats, as the hosting agent asks, what runs longer refuses the update and is never ended); then
  the app and OpenClaw's node host stop until the end (pause: the node host holds OpenClaw's state
  database, and the app starts new turns), and what still runs is ended the way OpenClaw ends it from its own chat
  (`sessions.abort`, drain). Then a copy of OpenClaw's databases and config (KEPT), then `openclaw update --channel
  stable --tag <version>` in the memory scope the agent passes (its repair and `doctor --fix` too), with
  time for the data it has (budget). An OpenClaw from the long-term line (2026.11.33 and later patches) puts itself
  on the extended-stable channel, which refuses --tag alone. However the update ended (done, failed, out of time), the
  version and the Gateway's health after it decide: the new one healthy, after `doctor --fix` if needed, else back.
- back: the version, databases and config from before the last update again (back_to). Chats, jobs and OpenClaw
  settings since are gone; the sign-ins stay as they are now (a refresh token works once: openclaw_side.carry_signins),
  and so do the model providers, their keys and the main model (carry_config), and everything of The Machine's.
- settle: an update or a back the server or agent died in, finished at the agent's next start (DOING says where), and
  what it paused started again.
- tidy: the copies an update or a back left (KEPT, BESIDE, the live set put aside) removed once it ended, verified,
  `keep_days` ago (default KEEP_DAYS; the nightly retention pass runs it too). Never while one is under way.

OpenClaw takes its own copy of the same databases first (`~/.openclaw.update-captures`); this one stays all the same.
OpenClaw's is best effort: it goes on without one when the copy fails or the disk is short, and its own docs call it
evidence for manual recovery, not a point to go back to; it is gone after a successful update. Going back here needs a
copy that is always there, checked, and taken with the version it belongs to.

The update keeps the old package too (KEPT_PACKAGE, checked to run), so going back never needs npm; with no room
for it nothing updates. The package copies live beside the package itself (BESIDE), on its own mount, so going back
switches it by rename also where npm's folder is mounted apart from the home folder; a rename that would not work
there refuses the update before anything changes. Going back changes nothing until the old package is staged and
checked beside the live one, the Gateway is stopped, and each database copy carries today's sign-ins and passes
SQLite's check; anything failing before the first rename (a full disk too) starts the Gateway from before again. Then
the files in the record switch by rename, the live set kept aside, and only a healthy Gateway on the old version that
still answers on the owner's main model counts; otherwise the live set comes back as it was. A refused or failed back
leaves the Machine as it was, and says so. While a switch is unresolved the record stays, and the hosting agent keeps
its marker for the next start.

An update that ends on the new version can still leave its run open: on a 4 GB test server 2026.11.33 took 1,615 s
from 2026.11.10, past OpenClaw's own budget, exited 1 with the new version healthy, and refused every later update
until `openclaw update repair`. A repair that does not close it is a failure, to try again. On a desktop with 13 GB of
OpenClaw data (2026-12-18) OpenClaw's own copy alone took 35 minutes, and its Gateway then took its full stop budget
to drain: a fixed limit cut that update off, so the limit grows with the data (budget).

Reads a JSON payload on stdin ({have, want, bridge, scope, drain, keep_chats, keep_days}); its last output line is the result as
JSON, or {"error": why}."""
from __future__ import annotations

import fcntl
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
import urllib.parse
from contextlib import closing, contextmanager
from pathlib import Path

from machine import openclaw_gateway
from machine.credentials import openclaw_side, vault

LAYER = 0  # OpenClaw's own files and command, as the owner (a leaf)

HOME = Path.home()
GATEWAY = 'openclaw-gateway.service'
APP_UNIT = 'personal-assistant.service'  # The Machine's app: it starts turns
NODE_UNIT = 'openclaw-node.service'  # OpenClaw's node host (self-hosted Machines): it holds OpenClaw's state database
BRIDGE = 'personal-assistant-bridge'


def installed():
    """(the `openclaw` command, the package it runs): ~/.local's on a hosted Machine (npm -g --prefix ~/.local), else
    the one on PATH (mise, nvm, a system Node), followed to its package folder."""
    command = HOME / '.local/bin/openclaw'
    if command.exists() or not shutil.which('openclaw'):
        return command, HOME / '.local/lib/node_modules/openclaw'
    command = Path(shutil.which('openclaw'))
    for folder in Path(os.path.realpath(command)).parents:
        if (load(folder / 'package.json') or {}).get('name') == 'openclaw':
            return command, folder
    return command, command.parent.parent / 'lib/node_modules/openclaw'


def load(path):
    try:
        found = json.loads(path.read_text())
    except (OSError, ValueError):
        return None
    return found if isinstance(found, dict) else None


OPENCLAW, PACKAGE = installed()
# One copy, the owner's, replaced by the next update and removed keep_days after one ended (tidy); not in the nightly
# backup. A newer OpenClaw migrates its databases and an older one refuses them, so going back needs these copies,
# not only the old package.
KEPT = HOME / '.local/share/openclaw-before-update'
DOING = KEPT / 'doing.json'  # the update or back under way: {action, have, want, stamp, step}
PAUSED = HOME / '.local/share/openclaw-update-paused.json'  # the units this command stopped, started again at its end
LOCK = HOME / '.local/share/openclaw-update.lock'  # one update, back, settle or tidy at a time
# The package copies, beside the package: a rename does not cross mounts, and npm's folder can be its own (2026-12-18)
BESIDE = PACKAGE.parent / '.openclaw-before-update'
STAGE = BESIDE / 'stage'  # the old package, installed and checked before it goes in
KEPT_PACKAGE = BESIDE / 'package'  # the package from before the update, a runnable copy: going back needs no npm
LIVE_PACKAGE = BESIDE / 'live-package'  # the package that ran before a back, until the old one runs healthy
ASIDE = '.after-update'  # the live files a back set aside: one set, the latest
# What going back carries from the live config into the old one: added to (providers, their key files, models) or
# taken whole (the main model and auth order), so a provider set up since the update keeps working
MERGED = (('models', 'providers'), ('secrets', 'providers'), ('agents', 'defaults', 'models'))
TAKEN = (('agents', 'defaults', 'model'), ('auth',))
SKIP = ('npm', 'cache', 'tmp', 'logs', 'workspace', 'browser', 'codex-home', 'node_modules', '.git')
BUDGET = 2700  # seconds OpenClaw's update may take itself at least; it took 1,615 s on a 4 GB test server (2026-12-17)
PER_GB = 300  # and per GB of its databases: its own copy of 13 GB took 35 minutes under memory pressure (2026-12-18)
BUDGET_MAX = 2 * 3600  # within the hosting agent's three hours for the whole command, a back included
DRAIN = 600  # seconds OpenClaw's running work gets to finish before what is left is ended (drain)
KEEP_DAYS = 7  # the copies an update or a back left stay this long once it ended (tidy)
VERSION = re.compile(r'\d{4}\.\d+\.\d+')


class Refused(RuntimeError):
    """Nothing changed: said as is."""


def run(args, timeout=300, stdin=None):
    """A command, never raising for its exit or its time: a timeout comes back as exit 124 saying so."""
    try:
        return subprocess.run(args, input=stdin, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(args, 124, '', f'{Path(args[0]).name} took longer than {timeout} s')
    except OSError as error:
        return subprocess.CompletedProcess(args, 127, '', str(error))


def openclaw(*args, timeout=300, within=()):
    """An `openclaw` command, once no Gateway start is under way (its cleanup would end a starting Gateway)."""
    openclaw_gateway.wait({})
    return run([*within, str(OPENCLAW), *args], timeout=timeout)


def tail(result, size=600):
    return ((result.stdout or '') + '\n' + (result.stderr or '')).strip()[-size:]


def say(text):
    print(text, flush=True)


def gateway(action):
    run(['systemctl', '--user', action, GATEWAY], timeout=300)


def stop_gateway():
    """The Gateway stopped, and seen stopped: nothing is switched under a Gateway still running."""
    gateway('stop')
    state = (run(['systemctl', '--user', 'is-active', GATEWAY], timeout=60).stdout or '').strip()
    if state not in ('inactive', 'failed'):
        gateway('start')
        raise Refused(f'OpenClaw\'s Gateway did not stop ({state or "unknown"}). Nothing changed.')


def unit_state(unit):
    return (run(['systemctl', '--user', 'is-active', unit], timeout=60).stdout or '').strip()


def pause():
    """The app and OpenClaw's node host stopped until this command ends (resume), the ones that ran written down first
    (PAUSED) so a run cut off starts them at its settle. The node host holds OpenClaw's state database, which the
    update refuses to migrate under it; the app starts new turns. Each stays stopped meanwhile: none is started midway.
    The hosting agent stops the app itself: one already stopped is left to whoever stopped it."""
    paused = [*((load(PAUSED) or {}).get('units') or [])]
    for unit in (APP_UNIT, NODE_UNIT):
        if unit in paused or unit_state(unit) not in ('active', 'activating', 'reloading'):
            continue
        paused.append(unit)
        PAUSED.parent.mkdir(parents=True, exist_ok=True)
        vault.write_private(PAUSED, json.dumps({'units': paused}).encode())
        run(['systemctl', '--user', 'stop', unit], timeout=300)
        if unit_state(unit) not in ('inactive', 'failed'):
            raise Refused(f'{unit} did not stop. Nothing changed.')
    return paused


def resume():
    """What pause stopped started again, once: the end of an update or a back however it ended, or its settle."""
    units = (load(PAUSED) or {}).get('units') or []
    for unit in units:
        run(['systemctl', '--user', 'start', unit], timeout=300)
    PAUSED.unlink(missing_ok=True)
    return units


def active_sessions():
    """The keys of OpenClaw's sessions with work running or queued now (its own `sessions.list` activeOnly), or None
    when the Gateway does not say."""
    found = openclaw('gateway', 'call', 'sessions.list', '--params', json.dumps({'activeOnly': True, 'limit': 500}),
                     '--json', '--timeout', '60000', timeout=120)
    try:
        sessions = json.loads(found.stdout or '').get('sessions')
    except (ValueError, AttributeError):
        return None
    if found.returncode or not isinstance(sessions, list):
        return None
    return [s['key'] for s in sessions if isinstance(s, dict) and isinstance(s.get('key'), str) and s.get('hasActiveRun') is not False]


def none_running():
    """Refused, nothing changed, while OpenClaw works on something or can't say (keep_chats: nobody's chat is ended)."""
    busy = active_sessions()
    if busy is None or busy:
        unsaid = ' (it could not say on what)' if busy is None else ''
        raise Refused(f'OpenClaw is still working{unsaid}. Nothing changed; it stays on the version it runs until a quieter moment.')


def drain(wait, pause_first, keep_chats=False):
    """OpenClaw's running work given `wait` seconds to finish, then the app and node host paused (pause_first), then
    what still runs ended the way OpenClaw's own Stop ends it (`sessions.abort` with its queue cleared): the update's
    own drain then has nothing left to wait for. A Gateway that does not answer is left to that drain, which OpenClaw
    bounds by the service's stop budget. With `keep_chats` none is ended: what still runs
    refuses the update (none_running), before the app stops and again after. Returns the sessions it ended."""
    deadline = time.monotonic() + max(0, wait)
    busy = active_sessions()
    if busy:
        say(f'Waiting up to {max(1, wait // 60)} minutes for {len(busy)} running OpenClaw session(s) to finish')
    while busy and time.monotonic() < deadline:
        time.sleep(min(15, max(1, deadline - time.monotonic())))
        busy = active_sessions()
    if keep_chats:
        none_running()
        pause_first()
        none_running()  # one started while the app stopped
        return []
    pause_first()
    ended = []
    for key in active_sessions() or ():
        result = openclaw('gateway', 'call', 'sessions.abort', '--params', json.dumps({'key': key, 'clearQueued': True}),
                          '--json', '--timeout', '60000', timeout=120)
        if not result.returncode:
            ended.append(key)
    if ended:
        say(f'Ended {len(ended)} OpenClaw session(s) that were still running')
    return ended


def stop_budget():
    """The seconds the Gateway's service gives it to stop (TimeoutStopUSec): OpenClaw drains its work within them."""
    text = (run(['systemctl', '--user', 'show', '--property=TimeoutStopUSec', GATEWAY], timeout=60).stdout or '').strip()
    text = text.partition('=')[2]
    units = {'h': 3600, 'min': 60, 's': 1, 'ms': 0.001, 'us': 1e-6}
    parts = re.findall(r'(\d+(?:\.\d+)?)\s*(h|min|ms|us|s)\b', text)
    found = sum(float(n) * units[u] for n, u in parts)
    return int(found) if 0 < found < 3 * 3600 else 330


def data_size():
    """OpenClaw's databases in bytes, with their write-ahead logs."""
    return sum(p.stat().st_size + (os.path.getsize(f'{p}-wal') if os.path.exists(f'{p}-wal') else 0) for p in databases().values())


def budget(data):
    """The seconds OpenClaw's own update gets: BUDGET, and PER_GB more for each GB of its databases (it copies them
    all first, and migrates them), at most BUDGET_MAX."""
    return int(min(BUDGET_MAX, BUDGET + PER_GB * data / 1e9))


def journal(**doing):
    """DOING, updated with `doing`, on the disk before the next step (atomic, synced); None clears it."""
    if not doing:
        DOING.unlink(missing_ok=True)
        vault.sync_folder(DOING.parent)
        return {}
    now = {**(load(DOING) or {}), **doing}
    vault.write_private(DOING, json.dumps(now).encode())
    return now


def synced(*paths):
    """Each file, and the folder of each, on the disk: what a reset after it must find."""
    for path in paths:
        if Path(path).is_file():
            fd = os.open(path, os.O_RDONLY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
    for folder in {Path(p).parent for p in paths}:
        vault.sync_folder(folder)


def package_version(folder):
    """The version of the OpenClaw package in `folder` (its package.json), or None."""
    found = (load(folder / 'package.json') or {}).get('version')
    return found if isinstance(found, str) and VERSION.fullmatch(found) else None


def version():
    found = VERSION.search(openclaw('--version', timeout=60).stdout or '')
    return found and found.group(0)


def runs(folder, want):
    """Whether the OpenClaw package in `folder` starts and says it is `want` (its own `--version`)."""
    if package_version(folder) != want:
        return False
    found = (load(folder / 'package.json') or {}).get('bin')
    entry = found.get('openclaw') if isinstance(found, dict) else found
    node = shutil.which('node') or '/usr/bin/node'
    return isinstance(entry, str) and want in (run([node, str(folder / entry), '--version'], timeout=120).stdout or '')


def size(folder):
    return sum(p.stat().st_size for p in Path(folder).rglob('*') if p.is_file() and not p.is_symlink())


def newer(a, b):
    return [*map(int, a.split('.'))] > [*map(int, b.split('.'))]


def healthy(bridge, wait=300, pause=10):
    """The Gateway answers its health check, with The Machine's bridge loaded when it had it before, within `wait`."""
    for attempt in range(wait // pause + 1):
        if attempt:
            time.sleep(pause)
        if not openclaw_gateway.accepts(openclaw_gateway.port({})):
            continue
        try:
            health = json.loads(openclaw('gateway', 'health', '--json', '--timeout', '20000', timeout=60).stdout or '{}')
        except ValueError:
            continue
        if isinstance(health, dict) and health.get('ok') and (not bridge or BRIDGE in ((health.get('plugins') or {}).get('loaded') or [])):
            return True
    return False


def databases(root=None):
    """OpenClaw's SQLite databases under ~/.openclaw ({relative path: path}), without lock files, caches, browsers."""
    root = Path(root or HOME / '.openclaw')
    found = {}
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and not (Path(folder) / d).is_symlink()]
        for name in files:
            path = Path(folder) / name
            if not name.endswith('.sqlite') or '.sqlite.' in name or path.is_symlink() or not path.is_file():
                continue
            try:
                with open(path, 'rb') as handle:
                    if handle.read(16) != b'SQLite format 3\x00':
                        continue
            except OSError:
                continue
            found[str(path.relative_to(root))] = path
    return found


def copy_db(path, target, deadline):
    """A consistent copy (SQLite's own backup, read-only, a few pages a step so the Gateway's writes go on), by `deadline`."""
    def in_time(status, remaining, total):
        if time.monotonic() > deadline:
            raise TimeoutError(f'{path.name} could not be copied in time')
    target.unlink(missing_ok=True)
    os.close(os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600))
    source = sqlite3.connect(f'file:{urllib.parse.quote(str(path))}?mode=ro', uri=True, timeout=30)
    copy = sqlite3.connect(target)
    try:
        source.backup(copy, pages=1024, progress=in_time, sleep=0.05)
    finally:
        copy.close()
        source.close()


def room(needs):
    """Whether each filesystem has the room asked of it ({folder: bytes}, folders on one disk counted together)."""
    total = {}
    for folder, need in needs.items():
        folder = Path(folder)
        while not folder.exists():
            folder = folder.parent
        device = folder.stat().st_dev
        total[device] = (total.get(device, (folder, 0))[0], total.get(device, (folder, 0))[1] + need)
    return all(shutil.disk_usage(str(folder)).free >= need for folder, need in total.values())


def renames_beside():
    """Whether a folder in BESIDE renames into the package's folder and back: the switch of a back, there. A rename does
    not cross mounts, and npm's folder can be mounted apart (also from the same disk)."""
    probe, there = BESIDE / 'rename-check', PACKAGE.parent / '.openclaw-rename-check'
    try:
        shutil.rmtree(there, ignore_errors=True)
        probe.mkdir(parents=True, exist_ok=True)
        os.replace(probe, there)
        os.replace(there, probe)
        return True
    except OSError:
        return False
    finally:
        shutil.rmtree(probe, ignore_errors=True)
        shutil.rmtree(there, ignore_errors=True)


def keep(have, budget=1200):
    """OpenClaw's package, databases and config kept (KEPT, the package BESIDE its own folder), with the version they
    belong to; nothing updates when it can't, or when there would be no room to put them back (the package staged once
    more beside it, the databases beside the live ones), each on its own disk."""
    sizes, package = data_size(), size(PACKAGE)
    if not room({KEPT: sizes + 5e8, HOME / '.openclaw': sizes * 1.5 + 5e8, PACKAGE.parent: package * 3}):
        raise Refused(f'Not enough free disk to keep a copy of OpenClaw ({(sizes + package) / 1e6:,.0f} MB) and room '
                      'to put it back before updating it. It stays on the version it runs.')
    shutil.rmtree(KEPT, ignore_errors=True)
    shutil.rmtree(BESIDE, ignore_errors=True)
    if not renames_beside():
        shutil.rmtree(BESIDE, ignore_errors=True)
        raise Refused(f'OpenClaw\'s package could not be switched by rename in {PACKAGE.parent}, so going back would not '
                      'work. It stays on the version it runs.')
    (KEPT / 'db').mkdir(parents=True, mode=0o700)
    os.chmod(KEPT, 0o700)
    os.chmod(BESIDE, 0o700)
    kept, deadline = {}, time.monotonic() + budget
    try:
        for rel, path in databases().items():
            copy = KEPT / 'db' / rel
            copy.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            copy_db(path, copy, deadline)
            kept[rel] = copy.stat().st_size
        shutil.copytree(PACKAGE, KEPT_PACKAGE, symlinks=True)
        if not runs(KEPT_PACKAGE, have):
            raise OSError(f'the copy of OpenClaw {have} does not run')
    except (OSError, sqlite3.Error, TimeoutError) as error:
        shutil.rmtree(KEPT, ignore_errors=True)
        shutil.rmtree(BESIDE, ignore_errors=True)
        raise Refused(f'OpenClaw could not be copied before the update ({str(error)[-200:]}). '
                      'It stays on the version it runs.')
    config = HOME / '.openclaw/openclaw.json'
    if config.exists():
        shutil.copy2(config, KEPT / 'openclaw.json')
    (KEPT / 'kept.json').write_text(json.dumps({'version': have, 'databases': kept}))
    return kept


def ended(how):
    """The kept copy's record says how and when the update or back it belongs to ended, verified: tidy counts from it."""
    record = load(KEPT / 'kept.json')
    if record is not None:
        record['ended'] = {'how': how, 'at': time.time()}
        (KEPT / 'kept.json').write_text(json.dumps(record))


def set_aside():
    """The live files a back put aside (<file>.after-update): the config and OpenClaw's databases with their logs."""
    root, found = HOME / '.openclaw', []
    if (root / ('openclaw.json' + ASIDE)).exists():
        found.append(root / ('openclaw.json' + ASIDE))
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and not (Path(folder) / d).is_symlink()]
        found += [Path(folder) / n for n in files if n.endswith(ASIDE) and n[:-len(ASIDE)].endswith(('.sqlite', '.sqlite-wal', '.sqlite-shm'))]
    return found


@contextmanager
def locked(wait=True):
    """This command's lock (LOCK): one update, back, settle or tidy at a time. Without `wait`, False when another holds it."""
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with open(LOCK, 'a') as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
        except BlockingIOError:
            yield False
            return
        yield True


def tidy(keep_days=KEEP_DAYS, now=None):
    """tidy_held under the lock; nothing when another run holds it (the nightly pass, during an update)."""
    with locked(wait=False) as mine:
        return tidy_held(keep_days, now) if mine else {'tidied': False, 'why': 'an update or a back is under way'}


def tidy_held(keep_days=KEEP_DAYS, now=None):
    """The copies an update or a back left removed once it ended keep_days ago: KEPT (going back to the version before
    goes with it), BESIDE, and the live set a back put aside. Never while one is under way (DOING); a copy whose record
    names no end, or files a run cut off left without one, count from when they were written."""
    now = time.time() if now is None else now
    if DOING.exists():
        return {'tidied': False, 'why': 'an update or a back is under way'}
    record, aside = load(KEPT / 'kept.json'), set_aside()
    stamp = (record or {}).get('ended', {}).get('at') if isinstance((record or {}).get('ended'), dict) else None
    if not isinstance(stamp, (int, float)):
        stamp = max((p.stat().st_mtime for p in (KEPT / 'kept.json', KEPT, BESIDE, *aside) if p.exists()), default=None)
    if stamp is None or now - stamp < keep_days * 86400:
        return {'tidied': False}
    freed = sum(size(p) for p in (KEPT, BESIDE) if p.exists())
    for path in aside:
        freed += path.stat().st_size
        path.unlink(missing_ok=True)
    shutil.rmtree(BESIDE, ignore_errors=True)
    shutil.rmtree(KEPT, ignore_errors=True)
    return {'tidied': True, 'freed_bytes': freed}


def kept_version():
    """The version KEPT belongs to, or None without a whole copy."""
    found = (load(KEPT / 'kept.json') or {}).get('version')
    return found if isinstance(found, str) and VERSION.fullmatch(found) else None


def stage_package(have):
    """OpenClaw `have` into STAGE and checked to run, beside the live one: the update's own copy (KEPT_PACKAGE), or
    npm for a copy kept without one; Refused when it can't be."""
    staged = STAGE / 'lib/node_modules/openclaw'
    if package_version(PACKAGE) == have or package_version(staged) == have:
        return
    shutil.rmtree(STAGE, ignore_errors=True)
    if package_version(KEPT_PACKAGE) == have:
        try:
            staged.parent.mkdir(parents=True)
            shutil.copytree(KEPT_PACKAGE, staged, symlinks=True)
        except OSError as error:
            shutil.rmtree(STAGE, ignore_errors=True)
            raise Refused(f'OpenClaw {have} could not be made ready to go back to ({str(error)[-200:]}). Nothing changed.')
        if runs(staged, have):
            return
        shutil.rmtree(STAGE, ignore_errors=True)
        raise Refused(f'The kept OpenClaw {have} does not run. Nothing changed.')
    import installer  # its npm steps: install scripts npm holds back run with exactly those allowed
    npm = shutil.which('npm') or '/usr/bin/npm'
    command = [npm, 'install', '-g', '--prefix', str(STAGE), f'openclaw@{have}']
    try:
        result = installer.run(command, timeout=1800)
        if result.returncode == 0:
            result = installer.allow_install_scripts(npm, command, tail(result, 4000), Say())
    except (OSError, subprocess.SubprocessError) as error:
        result = subprocess.CompletedProcess(command, 1, '', str(error))
    if result.returncode or package_version(STAGE / 'lib/node_modules/openclaw') != have:
        shutil.rmtree(STAGE, ignore_errors=True)
        raise Refused(f'OpenClaw {have} could not be installed to go back to ({tail(result, 300)}). Nothing changed.')


class Say:
    yes = None

    @staticmethod
    def say(text):
        say(text)


def carry_config(kept, live):
    """The config from before the update with today's providers, their keys and main model carried in (MERGED, TAKEN)."""
    for path in MERGED + TAKEN:
        found = live
        for key in path:
            found = found.get(key) if isinstance(found, dict) else None
        if found is None:
            continue
        into = kept
        for key in path[:-1]:
            if not isinstance(into.setdefault(key, {}), dict):
                raise ValueError(f'the config from before has no room for {".".join(path)}')
            into = into[key]
        old = into.get(path[-1])
        into[path[-1]] = {**old, **found} if path in MERGED and isinstance(old, dict) and isinstance(found, dict) else found
    return kept


def swap_files():
    """[[file, kept copy or None]]: every file the switch puts aside, each database with its -wal and -shm (whether
    there or not, so none is left beside a database it does not belong to), and the config."""
    kept, root = json.loads((KEPT / 'kept.json').read_text())['databases'], HOME / '.openclaw'
    files = [[str(root / 'openclaw.json'), str(KEPT / 'openclaw.json') if (KEPT / 'openclaw.json').exists() else None]]
    for rel in sorted(set(kept) | set(databases())):
        files += [[str(root / rel) + suffix, str(KEPT / 'db' / rel) if rel in kept and not suffix else None] for suffix in ('', '-wal', '-shm')]
    return files


def putback(file):
    return Path(file + '.putback')


def stage_data(files):
    """Each kept database and the config next to its live one (<name>.putback), the databases with today's sign-ins
    and checked, the config with today's providers (carry_config), all on the disk; Refused, the live ones untouched,
    when one can't be."""
    try:
        for file, copy in files:
            live, temp = Path(file), putback(file)
            Path(file + ASIDE).unlink(missing_ok=True)  # an older set aside goes: one set, the latest
            if not copy:
                continue
            live.parent.mkdir(parents=True, exist_ok=True)
            if live.name == 'openclaw.json':
                merged = carry_config(json.loads(Path(copy).read_text()), json.loads(live.read_text()) if live.exists() else {})
                vault.write_private(temp, json.dumps(merged, indent=2).encode())
                continue
            shutil.copy2(copy, temp)
        root = HOME / '.openclaw'
        copies = {str(Path(f).relative_to(root)): putback(f) for f, copy in files if copy and not f.endswith('openclaw.json')}
        openclaw_side.carry_signins(databases(), copies)
        for temp in copies.values():
            with closing(sqlite3.connect(temp)) as db:
                checked = db.execute('PRAGMA quick_check').fetchone()[0]
            if checked != 'ok':
                raise sqlite3.DatabaseError(f'{temp.name}: {checked}')
        synced(*[putback(f) for f, copy in files if copy])
    except (OSError, sqlite3.Error, ValueError, openclaw_side.OpenClawError) as error:
        raise Refused(f'OpenClaw\'s data from before could not be made ready ({str(error)[-300:]}). Nothing changed.')


def switch(files):
    """With the Gateway stopped: the live package and files aside, the staged ones in, all on the disk. Each step only
    once, so a switch cut off midway goes on from where it was."""
    staged = STAGE / 'lib/node_modules/openclaw'
    if staged.exists():
        if PACKAGE.exists() and not LIVE_PACKAGE.exists():
            os.replace(PACKAGE, LIVE_PACKAGE)
        os.replace(staged, PACKAGE)
    for file, copy in files:
        live, aside, temp = Path(file), Path(file + ASIDE), putback(file)
        if live.exists() and not aside.exists() and (temp.exists() or not copy):
            os.replace(live, aside)
        if temp.exists():
            os.replace(temp, live)
    synced(PACKAGE, *[f for f, copy in files])


def unswitch(files):
    """Back to the live set from before switch, as it was: its package and every file put aside (a file that was not
    there before goes)."""
    if LIVE_PACKAGE.exists():
        shutil.rmtree(PACKAGE, ignore_errors=True)
        os.replace(LIVE_PACKAGE, PACKAGE)
    for file, copy in files:
        live, aside = Path(file), Path(file + ASIDE)
        putback(file).unlink(missing_ok=True)
        if aside.exists():
            os.replace(aside, live)
        else:
            live.unlink(missing_ok=True)
    synced(PACKAGE, *[f for f, copy in files])


def route():
    """The model OpenClaw answers with now, and the providers in use it has no sign-in for; None when unread."""
    try:
        found = json.loads(openclaw('models', 'status', '--json', timeout=180).stdout or '')
    except ValueError:
        return None
    if not isinstance(found, dict) or not found.get('resolvedDefault'):
        return None
    return {'model': found['resolvedDefault'], 'missing': sorted((found.get('auth') or {}).get('missingProvidersInUse') or [])}


def same_route(before):
    """Whether OpenClaw still answers on the main model it had before a back, with no provider newly signed out."""
    if not before:
        return True
    now = route()
    return bool(now) and now['model'] == before['model'] and set(now['missing']) <= set(before['missing'])


def back_to(have, step=None, before=None):
    """OpenClaw `have` with its kept databases and config, or, when that does not run healthy on the main model it
    had (`before`, route()), exactly the live set from before. Raises unless it does; a resumed one (`step` from
    DOING) goes on from there."""
    doing = load(DOING) or {}
    files, stopped = doing.get('files'), False
    if step not in ('switching', 'switched'):
        try:  # up to the first rename: anything that fails leaves it as it was, the Gateway from before running
            journal(have=have, action=doing.get('action') or 'back', route=before or doing.get('route'), step='staging')
            stage_package(have)
            files = swap_files()
            need = sum(Path(c).stat().st_size for f, c in files if c) + 1e8
            if not room({HOME / '.openclaw': need}):
                raise Refused(f'Not enough free disk to put OpenClaw\'s data from before back ({need / 1e6:,.0f} MB). Nothing changed.')
            stopped = True
            stop_gateway()
            stage_data(files)
            journal(step='switching', files=files)
        except Exception as error:
            for file, copy in files or ():
                putback(file).unlink(missing_ok=True)
            if stopped:
                gateway('start')
            journal()  # nothing changed: no start of the agent tries it again by itself
            raise error if isinstance(error, Refused) else Refused(f'Going back stopped before it changed anything ({str(error)[-200:]}). Nothing changed.')
    else:
        stop_gateway()
    try:
        switch(files)
        journal(step='switched')
        gateway('restart')
        if version() == have and healthy(bridge=False) and same_route(load(DOING).get('route')):
            shutil.rmtree(LIVE_PACKAGE, ignore_errors=True)
            shutil.rmtree(STAGE, ignore_errors=True)
            journal()
            ended('back')
            return True
        why = f'OpenClaw {have} did not come up healthy on the model it answers with now'
    except OSError as error:
        why = f'switching to OpenClaw {have} stopped: {str(error)[-200:]}'
    say(why + '; the OpenClaw from before it runs again')
    gateway('stop')
    unswitch(files)  # raising here keeps the record: the next start goes on with it
    gateway('start')
    journal()
    raise RuntimeError(f'{why}, so it runs as before ({version() or "unknown"}).')


def leftovers(scope=()):
    """A run an update left open closed (OpenClaw refuses every later update until then); raises when it stays open."""
    if '"abandonedRun"' not in (openclaw('update', 'status', '--json', timeout=300).stdout or ''):
        return
    repair = openclaw('update', 'repair', '--json', timeout=1200, within=scope)
    if repair.returncode or '"abandonedRun"' in (openclaw('update', 'status', '--json', timeout=300).stdout or ''):
        raise RuntimeError(f'OpenClaw\'s last update run is still open, and its repair did not close it '
                           f'(exit {repair.returncode}): {tail(repair, 300)}. Try the update again.')


def settle(have, want, bridge, with_copy, why, scope=()):
    """After an update, however it ended: the new one healthy, else the old one back. Never neither."""
    now = version()
    down = now == want and unit_state(GATEWAY) in ('inactive', 'failed')  # an update that ended midway left it stopped
    if now == want and healthy(bridge, wait=30 if down else 300):
        journal()
        ended('updated')
        leftovers(scope)
        return {'openclaw': want, 'updated': True}
    if now == want:  # the new package is in, the Gateway is not up on it: OpenClaw's own repair, then look again
        why = tail(doctor(scope)) or why
        if healthy(bridge):
            journal()
            ended('updated')
            leftovers(scope)
            return {'openclaw': want, 'updated': True, 'repaired': True}
    if not have or not with_copy or (now == have and healthy(bridge, wait=60)):  # it changed nothing: nothing to undo
        journal()
        ended('unchanged')
        raise RuntimeError('OpenClaw did not update: ' + why)
    say(f'OpenClaw {want} did not come up healthy; going back to {have}')
    try:
        back_to(have)
    except RuntimeError as error:
        raise RuntimeError(f'OpenClaw did not update, and going back to {have} did not work either ({error}): {why}')
    raise RuntimeError(f'OpenClaw did not update, so it is back on {have}: {why}')


def doctor(scope=()):
    """`doctor --fix` with the Gateway stopped (migrations a new version needs to start), then the Gateway starts. In the
    update's memory scope too: outside it one, with the Gateway it starts, held 3.4 GB at once (a test, 2026-12-23)."""
    gateway('stop')
    try:
        return openclaw('doctor', '--fix', '--non-interactive', timeout=1800, within=scope)
    finally:
        gateway('start')


def update(payload):
    have, want = payload.get('have'), payload['want']
    scope = payload.get('scope') or ()
    leftovers(scope)  # an earlier run left open refuses this one
    if have and not newer(want, have):
        return {'openclaw': have, 'updated': False}
    keep_chats = bool(payload.get('keep_chats'))
    drain(int(payload.get('drain', DRAIN)), pause, keep_chats)  # the app stays stopped from here to the end (main: resume)
    data = data_size()
    with_copy = bool(have) and keep(have, budget=max(1200, int(120 * data / 1e9))) is not None
    say('Kept a copy of OpenClaw\'s data' if with_copy else 'No OpenClaw to keep a copy of')
    if keep_chats:
        none_running()  # one started during the copy: the Gateway ran all along
    journal(action='update', have=have, want=want, step='update')
    # A model set meanwhile stops it unchanged ("Config changed during"): it stays, and the next window tries again.
    # Its own time grows with the data; past it, the Gateway's stop budget for its drain and ten minutes to wrap up.
    seconds = budget(data)
    result = openclaw('update', '--channel', 'stable', '--tag', want, '--yes', '--json', '--timeout', str(seconds),
                      timeout=seconds + stop_budget() + 600, within=scope)
    return settle(have, want, bool(payload.get('bridge')), with_copy, tail(result), scope)


def back(payload):
    have, now = kept_version(), version()
    if not have or not now:
        raise Refused('There is no kept OpenClaw to go back to. It stays on the version it runs.')
    if not newer(now, have):
        return {'openclaw': now, 'updated': False}
    before = route()
    pause()  # the node host holds the state database the switch puts back
    journal(action='back', have=have, want=now, step='staging')
    back_to(have, before=before)
    return {'openclaw': have, 'updated': True, 'back': True}


def settle_left(payload):
    """An update or a back the server or agent died in (DOING): finished the way it would have been."""
    doing = load(DOING)
    if not doing or not doing.get('have'):
        return {'openclaw': version(), 'settled': False}
    if doing.get('action') == 'update' and doing.get('step') == 'update':
        return settle(doing['have'], doing.get('want'), False, kept_version() == doing['have'], 'the update was cut off',
                      payload.get('scope') or ())
    back_to(doing['have'], doing.get('step'))
    return {'openclaw': doing['have'], 'updated': True, 'back': True}


def tidy_action(payload):
    return tidy(int(payload.get('keep_days', KEEP_DAYS)))


ACTIONS = {'update': update, 'back': back, 'settle': settle_left, 'tidy': tidy_action}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1 or argv[0] not in ACTIONS:
        say(json.dumps({'error': 'usage: python3 -m machine.openclaw_update update|back|settle|tidy, payload on stdin'}))
        return 2
    try:
        payload = json.loads(sys.stdin.read() or '{}')
        if argv[0] == 'tidy':
            result = tidy_action(payload)
        else:
            with locked():
                try:
                    result = ACTIONS[argv[0]](payload)
                finally:  # done, failed or refused: what it paused starts again, and old copies go (keep_days)
                    resume()
                    try:
                        tidy_held(int(payload.get('keep_days', KEEP_DAYS)))
                    except (OSError, ValueError):
                        pass
    except Exception as error:  # the agent reads why from the last line (Refused: nothing changed)
        say(json.dumps({'error': str(error)[-800:]}))
        return 1
    say(json.dumps(result))
    return 0


if __name__ == '__main__':
    sys.exit(main())
