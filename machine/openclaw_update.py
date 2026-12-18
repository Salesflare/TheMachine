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
  and so do the model providers, their keys and the main model (carry_config), and everything of The Machine's.
- settle: an update or a back the server or agent died in, finished at the agent's next start (DOING says where).

The update keeps the old package too (KEPT_PACKAGE, checked to run), so going back never needs npm; with no room
for it nothing updates. Going back changes nothing until the old package is staged and checked beside the live one,
the Gateway is stopped, and each database copy carries today's sign-ins and passes SQLite's check; anything failing
before the first rename (a full disk too) starts the Gateway from before again. Then the files in the record switch by
rename, the live set kept aside, and only a healthy Gateway on the old version that still answers on the owner's main
model counts; otherwise the live set comes back as it was. A refused or failed back leaves the Machine as it was, and
says so. While a switch is unresolved the record stays, and the hosting agent keeps its marker for the next start.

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
from machine.credentials import openclaw_side, vault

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
KEPT_PACKAGE = KEPT / 'package'  # the package from before the update, a runnable copy: going back needs no npm
LIVE_PACKAGE = KEPT / 'live-package'  # the package that ran before a back, until the old one runs healthy
ASIDE = '.after-update'  # the live files a back set aside: one set, the latest
# What going back carries from the live config into the old one: added to (providers, their key files, models) or
# taken whole (the main model and auth order), so a provider set up since the update keeps working
MERGED = (('models', 'providers'), ('secrets', 'providers'), ('agents', 'defaults', 'models'))
TAKEN = (('agents', 'defaults', 'model'), ('auth',))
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


def keep(have, budget=1200):
    """OpenClaw's package, databases and config into KEPT, with the version they belong to; nothing updates when it
    can't, or when there would be no room to put them back (the package staged once more, the databases beside the live
    ones)."""
    sizes = sum(p.stat().st_size + (os.path.getsize(f'{p}-wal') if os.path.exists(f'{p}-wal') else 0) for p in databases().values())
    package = size(PACKAGE)
    if shutil.disk_usage(str(HOME)).free < sizes * 2.5 + package * 3 + 1e9:
        raise Refused(f'Not enough free disk to keep a copy of OpenClaw ({(sizes + package) / 1e6:,.0f} MB) and room '
                      'to put it back before updating it. It stays on the version it runs.')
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
        shutil.copytree(PACKAGE, KEPT_PACKAGE, symlinks=True)
        if not runs(KEPT_PACKAGE, have):
            raise OSError(f'the copy of OpenClaw {have} does not run')
    except (OSError, sqlite3.Error, TimeoutError) as error:
        shutil.rmtree(KEPT, ignore_errors=True)
        raise Refused(f'OpenClaw could not be copied before the update ({str(error)[-200:]}). '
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
            if shutil.disk_usage(str(HOME)).free < need:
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
    journal(action='update', have=have, want=want, step='update')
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
    before = route()
    journal(action='back', have=have, want=now, step='staging')
    back_to(have, before=before)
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
