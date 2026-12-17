"""OpenClaw's own update on a hosted Machine, as the owner: `python3 -m machine.openclaw_update update|back|settle`.

The hosting agent runs it (agent/parts/56_openclaw.py in the cloud repo) after the checks only root can do: the pinned
checksum, Node.js, a running backup, running turns. It stops the app and Chrome (with a marker saying so) and starts
them again afterwards; this command does the rest and always ends on one of the two: the new OpenClaw running healthy, or the
one from before back with its databases and config. Never half.

- update: a run an earlier update left open is closed first (leftovers), then a copy of OpenClaw's databases and
  config (KEPT), then `openclaw update --channel stable --tag <version>` in the memory scope the agent passes. An
  OpenClaw from the long-term line (2026.11.33 and later patches) puts itself on the extended-stable channel, which
  refuses --tag alone. However the update ended (done, failed, out of time), the version and the Gateway's health
  after it decide: the new one healthy, after `doctor --fix` if needed, else back.
- back: the version, databases and config from before the last update again (back_to). Chats, jobs and OpenClaw
  settings since are gone; the sign-ins stay as they are now (a refresh token works once: openclaw_side.carry_signins),
  and so does everything of The Machine's.
- settle: an update or a back the server or agent died in, finished at the agent's next start (DOING says where).

Going back changes nothing until the old package is installed and checked beside the live one, the Gateway is
stopped, and each database copy carries today's sign-ins and passes SQLite's check. Then everything switches by
rename, the live set kept aside, and only a healthy Gateway on the old version counts; otherwise the live set comes
back as it was. A refused or failed back leaves the Machine as it was, and says so.

An update that ends on the new version can still leave its run open: on a 4 GB test server 2026.11.33 took 1,615 s
from 2026.11.10, past OpenClaw's own budget, exited 1 with the new version healthy, and refused every later update
until `openclaw update repair`. A repair that does not close it is a failure, to try again.

Reads a JSON payload on stdin ({have, want, bridge, scope}); its last output line is the result as JSON, or
{"error": why}."""
from __future__ import annotations

import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
import urllib.parse
from contextlib import closing
from pathlib import Path

from machine import openclaw_gateway
from machine.credentials import openclaw_side

LAYER = 0  # OpenClaw's own files and command, as the owner (a leaf)

HOME = Path.home()
OPENCLAW = HOME / '.local/bin/openclaw'
GATEWAY = 'openclaw-gateway.service'
BRIDGE = 'personal-assistant-bridge'
# One copy, the owner's, replaced by the next update; not in the nightly backup. A newer OpenClaw migrates its
# databases and an older one refuses them, so going back needs these copies, not only the old package.
KEPT = HOME / '.local/share/openclaw-before-update'
DOING = KEPT / 'doing.json'  # the update or back under way: {action, have, want, stamp, step}
PACKAGE = HOME / '.local/lib/node_modules/openclaw'  # what ~/.local/bin/openclaw runs (npm -g --prefix ~/.local)
STAGE = KEPT / 'stage'  # the old package, installed and checked before it goes in
LIVE_PACKAGE = KEPT / 'live-package'  # the package that ran before a back, until the old one runs healthy
SKIP = ('npm', 'cache', 'tmp', 'logs', 'workspace', 'browser', 'codex-home', 'node_modules', '.git')
BUDGET = 2700  # seconds OpenClaw's update may take itself; it took 1,615 s on a 4 GB test server (2026-12-17)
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


def journal(**doing):
    """DOING, updated with `doing`, synced to the disk; None clears it."""
    if not doing:
        DOING.unlink(missing_ok=True)
        return {}
    now = {**(load(DOING) or {}), **doing}
    temp = DOING.with_name(DOING.name + '.new')
    temp.write_text(json.dumps(now))
    os.sync()  # it and what it points at are on the disk before any step that needs them after a reset
    os.replace(temp, DOING)
    return now


def load(path):
    try:
        found = json.loads(path.read_text())
    except (OSError, ValueError):
        return None
    return found if isinstance(found, dict) else None


def package_version(folder):
    """The version of the OpenClaw package in `folder` (its package.json), or None."""
    found = (load(folder / 'package.json') or {}).get('version')
    return found if isinstance(found, str) and VERSION.fullmatch(found) else None


def version():
    found = VERSION.search(openclaw('--version', timeout=60).stdout or '')
    return found and found.group(0)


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


def keep(have, budget=1200):
    """OpenClaw's databases and config into KEPT, with the version they belong to; nothing updates when it can't."""
    sizes = sum(p.stat().st_size + (os.path.getsize(f'{p}-wal') if os.path.exists(f'{p}-wal') else 0) for p in databases().values())
    if shutil.disk_usage(str(HOME)).free < sizes * 1.5 + 1e9:
        raise Refused(f'Not enough free disk to keep a copy of OpenClaw\'s data ({sizes / 1e6:,.0f} MB) before '
                      'updating it. It stays on the version it runs.')
    shutil.rmtree(KEPT, ignore_errors=True)
    (KEPT / 'db').mkdir(parents=True, mode=0o700)
    os.chmod(KEPT, 0o700)
    kept, deadline = {}, time.monotonic() + budget
    try:
        for rel, path in databases().items():
            copy = KEPT / 'db' / rel
            copy.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            copy_db(path, copy, deadline)
            kept[rel] = copy.stat().st_size
    except (OSError, sqlite3.Error, TimeoutError) as error:
        shutil.rmtree(KEPT, ignore_errors=True)
        raise Refused(f'OpenClaw\'s data could not be copied before the update ({str(error)[-200:]}). '
                      'It stays on the version it runs.')
    config = HOME / '.openclaw/openclaw.json'
    if config.exists():
        shutil.copy2(config, KEPT / 'openclaw.json')
    (KEPT / 'kept.json').write_text(json.dumps({'version': have, 'databases': kept}))
    return kept


def kept_version():
    """The version KEPT belongs to, or None without a whole copy."""
    found = (load(KEPT / 'kept.json') or {}).get('version')
    return found if isinstance(found, str) and VERSION.fullmatch(found) else None


def stage_package(have):
    """OpenClaw `have` installed into STAGE and checked, beside the live one; Refused when it can't be."""
    if package_version(PACKAGE) == have or package_version(STAGE / 'lib/node_modules/openclaw') == have:
        return
    import installer  # its npm steps: install scripts npm holds back run with exactly those allowed
    shutil.rmtree(STAGE, ignore_errors=True)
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


def stage_data():
    """Each kept database next to its live one (<name>.putback), with today's sign-ins and checked, and the config;
    Refused, the live ones untouched, when one can't be."""
    kept, root = json.loads((KEPT / 'kept.json').read_text())['databases'], HOME / '.openclaw'
    try:
        for rel in kept:
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            temp = path.with_name(path.name + '.putback')
            shutil.copy2(KEPT / 'db' / rel, temp)
            if path.exists():
                openclaw_side.carry_signins(path, temp)
            with closing(sqlite3.connect(temp)) as db:
                checked = db.execute('PRAGMA quick_check').fetchone()[0]
            if checked != 'ok':
                raise sqlite3.DatabaseError(f'{rel}: {checked}')
        if (KEPT / 'openclaw.json').exists():
            shutil.copy2(KEPT / 'openclaw.json', root / 'openclaw.json.putback')
    except (OSError, sqlite3.Error, ValueError, openclaw_side.OpenClawError) as error:
        for temp in root.rglob('*.putback'):
            temp.unlink(missing_ok=True)
        raise Refused(f'OpenClaw\'s data from before could not be made ready ({str(error)[-300:]}). Nothing changed.')


def live_files(stamp):
    """[(live file, its place aside)] for every database (with -wal and -shm) and the config, as now."""
    root = HOME / '.openclaw'
    files = [root / 'openclaw.json'] + [Path(f'{p}{s}') for p in databases().values() for s in ('', '-wal', '-shm')]
    return [(f, f.with_name(f'{f.name}.after-update-{stamp}')) for f in files if f.exists()]


def switch(stamp):
    """With the Gateway stopped: the live package and data aside, the staged ones in. Each step only once, so a
    switch cut off midway goes on from where it was."""
    staged = STAGE / 'lib/node_modules/openclaw'
    if staged.exists():
        if PACKAGE.exists() and not LIVE_PACKAGE.exists():
            os.replace(PACKAGE, LIVE_PACKAGE)
        os.replace(staged, PACKAGE)
    root = HOME / '.openclaw'
    if any(root.rglob('*.putback')):
        for live, aside in live_files(stamp):
            if not aside.exists():
                os.replace(live, aside)
        for temp in root.rglob('*.putback'):
            os.replace(temp, temp.with_name(temp.name[:-len('.putback')]))


def unswitch(stamp):
    """Back to the live set from before switch, as it was: its package and every file kept aside."""
    if LIVE_PACKAGE.exists():
        shutil.rmtree(PACKAGE, ignore_errors=True)
        os.replace(LIVE_PACKAGE, PACKAGE)
    root = HOME / '.openclaw'
    for temp in root.rglob('*.putback'):
        temp.unlink()
    for aside in root.rglob(f'*.after-update-{stamp}'):
        os.replace(aside, aside.with_name(aside.name[:-len(f'.after-update-{stamp}')]))


def back_to(have, step=None):
    """OpenClaw `have` with its kept databases and config, or, when that does not run healthy, exactly the live set
    from before. Raises unless `have` runs healthy; a resumed one (`step` from DOING) goes on from there."""
    doing = load(DOING) or {}
    stamp = doing.get('stamp') or time.strftime('%Y%m%d%H%M%S')
    journal(have=have, stamp=stamp, action=doing.get('action') or 'back')
    if step not in ('switching', 'switched'):
        try:
            stage_package(have)
            stop_gateway()
            try:
                stage_data()
            except Refused:
                gateway('start')
                raise
        except Refused:
            journal()  # nothing changed: no start of the agent tries it again by itself
            raise
    else:
        stop_gateway()
    journal(step='switching')
    try:
        switch(stamp)
        journal(step='switched')  # syncs the switch too
        gateway('restart')
        if version() == have and healthy(bridge=False):
            shutil.rmtree(LIVE_PACKAGE, ignore_errors=True)
            shutil.rmtree(STAGE, ignore_errors=True)
            journal()
            return True
        why = f'OpenClaw {have} did not come up healthy'
    except OSError as error:
        why = f'switching to OpenClaw {have} stopped: {str(error)[-200:]}'
    say(why + '; the OpenClaw from before it runs again')
    gateway('stop')
    unswitch(stamp)
    gateway('start')
    journal()
    raise RuntimeError(f'{why}, so it runs as before ({version() or "unknown"}).')


def leftovers():
    """A run an update left open closed (OpenClaw refuses every later update until then); raises when it stays open."""
    if '"abandonedRun"' not in (openclaw('update', 'status', '--json', timeout=300).stdout or ''):
        return
    repair = openclaw('update', 'repair', '--json', timeout=1200)
    if repair.returncode or '"abandonedRun"' in (openclaw('update', 'status', '--json', timeout=300).stdout or ''):
        raise RuntimeError(f'OpenClaw\'s last update run is still open, and its repair did not close it '
                           f'(exit {repair.returncode}): {tail(repair, 300)}. Try the update again.')


def settle(have, want, bridge, with_copy, why):
    """After an update, however it ended: the new one healthy, else the old one back. Never neither."""
    now = version()
    if now == want and healthy(bridge):
        journal()
        leftovers()
        return {'openclaw': want, 'updated': True}
    if now == want:  # the new package is in, the Gateway is not up on it: OpenClaw's own repair, then look again
        why = tail(doctor()) or why
        if healthy(bridge):
            journal()
            leftovers()
            return {'openclaw': want, 'updated': True, 'repaired': True}
    if not have or not with_copy or (now == have and healthy(bridge, wait=60)):  # it changed nothing: nothing to undo
        journal()
        raise RuntimeError('OpenClaw did not update: ' + why)
    say(f'OpenClaw {want} did not come up healthy; going back to {have}')
    try:
        back_to(have)
    except RuntimeError as error:
        raise RuntimeError(f'OpenClaw did not update, and going back to {have} did not work either ({error}): {why}')
    raise RuntimeError(f'OpenClaw did not update, so it is back on {have}: {why}')


def doctor():
    """`doctor --fix` with the Gateway stopped (migrations a new version needs to start), then the Gateway starts."""
    gateway('stop')
    try:
        return openclaw('doctor', '--fix', '--non-interactive', timeout=1800)
    finally:
        gateway('start')


def update(payload):
    have, want = payload.get('have'), payload['want']
    leftovers()  # an earlier run left open refuses this one
    if have and not newer(want, have):
        return {'openclaw': have, 'updated': False}
    with_copy = bool(have) and keep(have) is not None
    say('Kept a copy of OpenClaw\'s data' if with_copy else 'No OpenClaw to keep a copy of')
    journal(action='update', have=have, want=want, stamp=time.strftime('%Y%m%d%H%M%S'), step='update')
    # A model set meanwhile stops it unchanged ("Config changed during"): it stays, and the next window tries again
    result = openclaw('update', '--channel', 'stable', '--tag', want, '--yes', '--json', '--timeout', str(BUDGET),
                      timeout=BUDGET + 600, within=payload.get('scope') or ())
    return settle(have, want, bool(payload.get('bridge')), with_copy, tail(result))


def back(payload):
    have, now = kept_version(), version()
    if not have or not now:
        raise Refused('There is no kept OpenClaw to go back to. It stays on the version it runs.')
    if not newer(now, have):
        return {'openclaw': now, 'updated': False}
    journal(action='back', have=have, want=now, stamp=time.strftime('%Y%m%d%H%M%S'), step='staging')
    back_to(have)
    return {'openclaw': have, 'updated': True, 'back': True}


def settle_left(payload):
    """An update or a back the server or agent died in (DOING): finished the way it would have been."""
    doing = load(DOING)
    if not doing or not doing.get('have'):
        return {'openclaw': version(), 'settled': False}
    if doing.get('action') == 'update' and doing.get('step') == 'update':
        return settle(doing['have'], doing.get('want'), False, kept_version() == doing['have'], 'the update was cut off')
    back_to(doing['have'], doing.get('step'))
    return {'openclaw': doing['have'], 'updated': True, 'back': True}


ACTIONS = {'update': update, 'back': back, 'settle': settle_left}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1 or argv[0] not in ACTIONS:
        say(json.dumps({'error': 'usage: python3 -m machine.openclaw_update update|back|settle, payload on stdin'}))
        return 2
    try:
        result = ACTIONS[argv[0]](json.loads(sys.stdin.read() or '{}'))
    except Exception as error:  # the agent reads why from the last line (Refused: nothing changed)
        say(json.dumps({'error': str(error)[-800:]}))
        return 1
    say(json.dumps(result))
    return 0


if __name__ == '__main__':
    sys.exit(main())
