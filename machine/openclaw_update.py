"""OpenClaw's own update on a hosted Machine, as the owner: `python3 -m machine.openclaw_update update|back|settle`.

The hosting agent runs it (agent/parts/56_openclaw.py in the cloud repo) after the checks only root can do: the pinned
checksum, Node.js, a running backup, running turns. It stops the app and Chrome (with a marker saying so) and starts
them again afterwards; this command does the rest and always ends on one of the two: the new OpenClaw running healthy, or the
one from before back with its databases and config. Never half.

- update: a copy of OpenClaw's databases and config first (KEPT), then
  `openclaw update --channel stable --tag <version>` in the memory scope the agent passes. An OpenClaw from the
  long-term line (2026.11.33 and later patches) puts itself on the extended-stable channel, which refuses --tag alone.
  However the update ended (done, failed, out of time), the version and the Gateway's health after it decide (settle).
- back: the version, databases and config from before the last update again. Chats, jobs and OpenClaw settings since
  are gone; the sign-ins stay as they are now (a refresh token works once: openclaw_side.carry_signins), and so does
  everything of The Machine's.
- settle: an update the server or agent died in, ended at the agent's next start like any other.

An update that ends on the new version can still leave its run open: on a 4 GB test server 2026.11.33 took 1,615 s
from 2026.11.10, past OpenClaw's own budget, exited 1 with the new version healthy, and refused every later update
until `openclaw update repair` (leftovers).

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
SKIP = ('npm', 'cache', 'tmp', 'logs', 'workspace', 'browser', 'codex-home', 'node_modules', '.git')
HELD_SCRIPTS = re.compile(r'--allow-scripts=([\w@./,-]+)')
BUDGET = 2700  # seconds OpenClaw's update may take itself; it took 1,615 s on a 4 GB test server (2026-12-17)
VERSION = re.compile(r'\d{4}\.\d+\.\d+')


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
        raise RuntimeError(f'Not enough free disk to keep a copy of OpenClaw\'s data ({sizes / 1e6:,.0f} MB) before '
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
        raise RuntimeError(f'OpenClaw\'s data could not be copied before the update ({str(error)[-200:]}). '
                           'It stays on the version it runs.')
    config = HOME / '.openclaw/openclaw.json'
    if config.exists():
        shutil.copy2(config, KEPT / 'openclaw.json')
    (KEPT / 'kept.json').write_text(json.dumps({'version': have, 'databases': kept}))
    return kept


def kept_version():
    """The version KEPT belongs to, or None without a whole copy."""
    try:
        found = json.loads((KEPT / 'kept.json').read_text()).get('version')
    except (OSError, ValueError, AttributeError):
        return None
    return found if isinstance(found, str) and VERSION.fullmatch(found) else None


def put_back():
    """The kept databases (no -wal/-shm) and config back, Gateway stopped; databases only the newer one made set aside."""
    kept = json.loads((KEPT / 'kept.json').read_text())['databases']
    root, stamp = HOME / '.openclaw', time.strftime('%Y%m%d%H%M%S')
    for rel, path in databases().items():
        if rel not in kept:
            for suffix in ('', '-wal', '-shm'):
                if Path(str(path) + suffix).exists():
                    os.replace(str(path) + suffix, f'{path}.after-update-{stamp}{suffix}')
    for rel in kept:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        temp = path.with_name(path.name + '.putback')
        shutil.copy2(KEPT / 'db' / rel, temp)
        if path.exists():
            try:
                openclaw_side.carry_signins(path, temp)
            except (sqlite3.Error, ValueError, openclaw_side.OpenClawError) as error:
                say(f'{rel}: sign-ins as they were before the update ({str(error)[:200]})')
        for suffix in ('-wal', '-shm'):
            Path(str(path) + suffix).unlink(missing_ok=True)
        os.replace(temp, path)
    if (KEPT / 'openclaw.json').exists():
        shutil.copy2(KEPT / 'openclaw.json', root / 'openclaw.json')


def npm_install(want):
    """OpenClaw `want` into ~/.local with its install scripts allowed (npm 11.16+ holds them); more held: again."""
    npm = shutil.which('npm') or '/usr/bin/npm'
    command = [npm, 'install', '-g', '--prefix', str(HOME / '.local'), f'openclaw@{want}']
    result = run([*command, '--allow-scripts=openclaw'], timeout=1800)
    held = HELD_SCRIPTS.search(tail(result, 4000))
    if not result.returncode and held and held.group(1) != 'openclaw':
        result = run([*command, f'--allow-scripts={held.group(1)}'], timeout=1800)
    return result


def doctor():
    """`doctor --fix` with the Gateway stopped (migrations a new version needs to start), then the Gateway starts."""
    gateway('stop')
    try:
        return openclaw('doctor', '--fix', '--non-interactive', timeout=1800)
    finally:
        gateway('start')


def rollback(have, with_copy):
    """OpenClaw `have` again (package, and the kept databases and config with the copy), Gateway stopped; True when it
    then runs healthy."""
    gateway('stop')
    npm_install(have)
    if with_copy:
        try:
            put_back()
        except (OSError, ValueError, KeyError) as error:
            say(f'databases not put back: {str(error)[-300:]}')
    gateway('restart')
    return version() == have and healthy(bridge=False)


def leftovers():
    """{} or {'update_repair': exit} after closing a run OpenClaw left open, which refuses later updates."""
    if '"abandonedRun"' not in (openclaw('update', 'status', '--json', timeout=300).stdout or ''):
        return {}
    return {'update_repair': openclaw('update', 'repair', '--json', timeout=1200).returncode}


def settle(have, want, bridge, with_copy, why):
    """After an update, however it ended: the new one healthy, else the old one back. Never neither."""
    now = version()
    if now == want and healthy(bridge):
        return {'openclaw': want, 'updated': True, **leftovers()}
    if now == want:  # the new package is in, the Gateway is not up on it: OpenClaw's own repair, then look again
        why = tail(doctor()) or why
        if healthy(bridge):
            return {'openclaw': want, 'updated': True, 'repaired': True, **leftovers()}
    if not have or (now == have and healthy(bridge, wait=60)):  # it changed nothing: nothing to undo
        raise RuntimeError('OpenClaw did not update: ' + why)
    say(f'OpenClaw {want} did not come up healthy; going back to {have}')
    back_ok = rollback(have, with_copy)
    raise RuntimeError('OpenClaw did not update, ' + (f'so it is back on {have}: ' if back_ok else
                       f'and going back to {have} did not work either: ') + why)


def update(payload):
    have, want = payload.get('have'), payload['want']
    with_copy = bool(have) and keep(have) is not None
    say('Kept a copy of OpenClaw\'s data' if with_copy else 'No OpenClaw to keep a copy of')
    for attempt in range(3):  # a model set meanwhile stops it unchanged, asking for a rerun
        result = openclaw('update', '--channel', 'stable', '--tag', want, '--yes', '--json', '--timeout', str(BUDGET),
                          timeout=BUDGET + 600, within=payload.get('scope') or ())
        if 'Config changed during' not in tail(result, 4000):
            break
    return settle(have, want, bool(payload.get('bridge')), with_copy, tail(result))


def back(payload):
    have, now = kept_version(), version()
    if not have or not now:
        raise RuntimeError('There is no kept OpenClaw to go back to. It stays on the version it runs.')
    if not newer(now, have):
        return {'openclaw': now, 'updated': False}
    if not rollback(have, True):
        raise RuntimeError(f'OpenClaw {have} did not come up healthy after going back to it')
    return {'openclaw': have, 'updated': True, 'back': True}


def settle_left(payload):
    """An update the server or agent died in: ended like any other, only with the copy kept for that update."""
    have, want = payload.get('have'), payload.get('want')
    if not want or kept_version() != have:
        return {'openclaw': version(), 'settled': False}
    return settle(have, want, False, True, 'the update was cut off')


ACTIONS = {'update': update, 'back': back, 'settle': settle_left}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1 or argv[0] not in ACTIONS:
        say(json.dumps({'error': 'usage: python3 -m machine.openclaw_update update|back|settle, payload on stdin'}))
        return 2
    try:
        result = ACTIONS[argv[0]](json.loads(sys.stdin.read() or '{}'))
    except Exception as error:  # the agent reads why from the last line
        say(json.dumps({'error': str(error)[-800:]}))
        return 1
    say(json.dumps(result))
    return 0


if __name__ == '__main__':
    sys.exit(main())
