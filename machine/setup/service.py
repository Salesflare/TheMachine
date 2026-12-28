"""How The Machine runs in the background, per operating system.

Linux: systemd user units; journald keeps their logs. macOS: launchd agents in ~/Library/LaunchAgents, logging
to ~/Library/Logs/TheMachine. Windows: The Machine runs inside WSL2, which is Linux (see install.ps1).
ASSISTANT_SERVICE_MANAGER=systemd|launchd|none overrides the choice.

Every command here takes the caller's `run`, so the caller's own tests see the exact commands."""
import json
import os
import plistlib
import re
import shlex
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from machine import openclaw_cli

UNIT_NAME = 'personal-assistant.service'
LABEL_PREFIX = 'computer.themachine.'
LABEL = LABEL_PREFIX + 'assistant'
LOG_LIMIT = 20 * 1024 * 1024  # a launchd log is trimmed to its last part at start beyond this


def default_run(args, timeout=60, **kwargs):
    kwargs.setdefault('capture_output', True)
    kwargs.setdefault('text', True)
    try:
        return openclaw_cli.run_any(args, timeout=timeout, **kwargs)
    except (OSError, subprocess.TimeoutExpired) as error:
        return subprocess.CompletedProcess(args, 127, '', str(error))


def manager():
    forced = os.environ.get('ASSISTANT_SERVICE_MANAGER', '').strip().lower()
    if forced in ('systemd', 'launchd', 'none'):
        return forced
    if sys.platform == 'darwin':
        return 'launchd'
    if sys.platform.startswith('linux'):
        return 'systemd'
    return 'none'


def available():
    """A service manager this account can use is here."""
    return {'systemd': lambda: bool(shutil.which('systemctl')), 'launchd': lambda: bool(shutil.which('launchctl'))}.get(
        manager(), lambda: False)()


def wsl():
    """Running inside Windows Subsystem for Linux."""
    try:
        return 'microsoft' in Path('/proc/sys/kernel/osrelease').read_text().lower()
    except OSError:
        return False


def source_unit(account):
    """The unit a source's own process runs as (the Telegram and Signal chat mirrors), named after its account id:
    the-machine-personal-signal.service."""
    return f"the-machine-{re.sub(r'[^A-Za-z0-9_-]', '-', str(account['id']))}.service"


def label(unit=UNIT_NAME):
    """The launchd label for a unit name: personal-assistant.service is computer.themachine.assistant,
    the-machine-wacli-x.service is computer.themachine.wacli-x. OpenClaw's own LaunchAgent goes by its label."""
    if unit.startswith('ai.openclaw.'):
        return unit
    if unit == UNIT_NAME:
        return LABEL
    return LABEL_PREFIX + re.sub(r'^the-machine-', '', unit.removesuffix('.service'))


def home():
    return Path(os.environ.get('HOME') or Path.home())


def definition_path(unit=UNIT_NAME, base=None):
    """Where the unit (Linux) or agent plist (macOS) lives."""
    base = Path(base or home())
    if manager() == 'launchd':
        return base / 'Library/LaunchAgents' / f'{label(unit)}.plist'
    return base / '.config/systemd/user' / unit


def log_path(unit=UNIT_NAME, base=None):
    """The log file of a launchd agent (systemd units log to the journal instead)."""
    return Path(base or home()) / 'Library/Logs/TheMachine' / f"{label(unit).removeprefix(LABEL_PREFIX)}.log"


def plist_text(program, workdir=None, env=None, unit=UNIT_NAME, base=None, throttle=10, calendar=None):
    """A launchd agent that starts at login, restarts when it ends and logs to log_path(). With `calendar` (a
    StartCalendarInterval dict such as {'Hour': 4, 'Minute': 0}) it is a scheduled job instead: it runs at that time
    only, never at load, and is not restarted. launchd runs a time the Mac slept through once it wakes."""
    log = str(log_path(unit, base))
    agent = {'Label': label(unit), 'ProgramArguments': [str(p) for p in program], 'RunAtLoad': True, 'KeepAlive': True,
             'ThrottleInterval': throttle, 'ProcessType': 'Background', 'Umask': 0o077,
             'StandardOutPath': log, 'StandardErrorPath': log}
    if calendar:
        agent.update(RunAtLoad=False, KeepAlive=False, StartCalendarInterval=dict(calendar))
    if workdir:
        agent['WorkingDirectory'] = str(workdir)
    if env:
        agent['EnvironmentVariables'] = {k: str(v) for k, v in env.items()}
    return plistlib.dumps(agent, sort_keys=False).decode()


def _domain():
    return f'gui/{os.getuid()}'


def _target(unit):
    return f'{_domain()}/{label(unit)}'


def _ok(args):
    return subprocess.CompletedProcess(args, 0, '', '')


def reload(run=default_run):
    """systemd reads changed unit files; launchd reads a plist when it is bootstrapped, so nothing to do there."""
    if manager() == 'launchd':
        return _ok(['launchctl'])
    return run(['systemctl', '--user', 'daemon-reload'], timeout=30)


def loaded(unit=UNIT_NAME, run=default_run):
    if manager() == 'launchd':
        return run(['launchctl', 'print', _target(unit)], timeout=15).returncode == 0
    return run(['systemctl', '--user', 'is-enabled', unit], timeout=15).returncode == 0


LOAD_WAIT = 45  # seconds to keep trying to load an agent again: launchd ends a job that does not stop after 20
STILL_ENDING = (5, 36, 37)  # launchctl's I/O error and the two "already in progress"


def _load(unit, run):
    """Load the agent. launchd refuses while the job that was just unloaded is still stopping (bootout does not always
    wait for that), and a refused load left the Mac without The Machine: tried again until the old one is gone."""
    until = time.monotonic() + LOAD_WAIT
    while True:
        result = run(['launchctl', 'bootstrap', _domain(), str(definition_path(unit))], timeout=60)
        if result.returncode not in STILL_ENDING or time.monotonic() >= until:
            return result
        time.sleep(1)


def enable(unit=UNIT_NAME, run=default_run):
    """Start at login from now on (launchd: load the agent; it starts right away)."""
    if manager() == 'launchd':
        log_path(unit).parent.mkdir(parents=True, exist_ok=True)
        run(['launchctl', 'bootout', _target(unit)], timeout=30)  # a changed plist is only read when loaded again
        enabled = run(['launchctl', 'enable', _target(unit)], timeout=15)
        if enabled.returncode:
            return enabled
        return _load(unit, run)
    return run(['systemctl', '--user', 'enable', unit], timeout=60)


def enable_now(unit=UNIT_NAME, run=default_run):
    if manager() == 'launchd':
        return enable(unit, run)
    return run(['systemctl', '--user', 'enable', '--now', unit], timeout=60)


def restart(unit=UNIT_NAME, run=default_run, timeout=60):
    if manager() == 'launchd':
        result = run(['launchctl', 'kickstart', '-k', _target(unit)], timeout=timeout)
        if result.returncode and definition_path(unit).exists():  # not loaded (stopped, or never started): load it
            result = _load(unit, run)
        return result
    return run(['systemctl', '--user', 'restart', unit], timeout=timeout)


def try_restart(unit=UNIT_NAME, run=default_run):
    """Restart only when it runs."""
    if manager() == 'launchd':
        result = run(['launchctl', 'print', _target(unit)], timeout=15)
        if result.returncode or not re.search(r'^\s*state = running\s*$', result.stdout or '', re.M):
            return _ok(result.args)
        return run(['launchctl', 'kickstart', '-k', _target(unit)], timeout=60)
    return run(['systemctl', '--user', 'try-restart', unit], timeout=60)


def start(unit=UNIT_NAME, run=default_run):
    if manager() == 'launchd':
        if loaded(unit, run):
            return run(['launchctl', 'kickstart', _target(unit)], timeout=60)
        return _load(unit, run)
    return run(['systemctl', '--user', 'start', unit], timeout=60)


def start_soon(unit, run=default_run):
    """Start a job of ours without waiting for its end; one that runs goes on."""
    if manager() == 'launchd':
        return run(['launchctl', 'kickstart', _target(unit)], timeout=60)
    return run(['systemctl', '--user', 'start', '--no-block', unit], timeout=60)


def stop(unit=UNIT_NAME, run=default_run):
    """Stop it until the next start or login (launchd: unload the agent; KeepAlive would restart a plain kill)."""
    if manager() == 'launchd':
        result = run(['launchctl', 'bootout', _target(unit)], timeout=60)
        return _ok(result.args) if result.returncode and not loaded(unit, run) else result
    return run(['systemctl', '--user', 'stop', unit], timeout=60)


def disable_now(unit=UNIT_NAME, run=default_run):
    if manager() == 'launchd':
        disabled = run(['launchctl', 'disable', _target(unit)], timeout=15)
        if disabled.returncode:
            return disabled
        return stop(unit, run)
    return run(['systemctl', '--user', 'disable', '--now', unit], timeout=60)


def active(unit=UNIT_NAME, run=default_run):
    if not available():
        return False
    if manager() == 'launchd':
        return bool(re.search(r'^\s*state = running\s*$', run(['launchctl', 'print', _target(unit)], timeout=15).stdout or '', re.M))
    return run(['systemctl', '--user', 'is-active', unit], timeout=15).stdout.strip() == 'active'


def status_text(unit=UNIT_NAME, run=default_run):
    if manager() == 'launchd':
        result = run(['launchctl', 'print', _target(unit)], timeout=15)
        if result.returncode:
            return f'{label(unit)}: not loaded ({definition_path(unit)})'
        keep = [line.strip() for line in result.stdout.splitlines()
                if re.match(r'\s*(state|pid|last exit code|runs|program|path) =', line)]
        return f'{label(unit)}\n  ' + '\n  '.join(keep) + f'\n  log = {log_path(unit)}'
    result = run(['systemctl', '--user', 'status', unit, '--no-pager', '-n', '0'], timeout=15)
    return (result.stdout or result.stderr).rstrip()


def environment(unit=UNIT_NAME, run=default_run):
    """The environment the service is configured with, as a dict."""
    if manager() == 'launchd':
        try:
            return dict(plistlib.loads(definition_path(unit).read_bytes()).get('EnvironmentVariables') or {})
        except (OSError, ValueError, plistlib.InvalidFileException):
            return {}
    text = run(['systemctl', '--user', 'show', unit, '-p', 'Environment', '--value'], timeout=15).stdout or ''
    try:
        parts = shlex.split(text)
    except ValueError:
        parts = text.split()
    return dict(part.split('=', 1) for part in parts if '=' in part)


def logs(unit=UNIT_NAME, lines=50, follow=False, run=default_run):
    """The service's recent log lines (follow: keep printing, in the terminal)."""
    if manager() == 'launchd':
        path = log_path(unit)
        if follow:
            return subprocess.call(['tail', '-n', str(lines), '-F', str(path)])
        try:
            with path.open('rb') as handle:
                handle.seek(0, 2)
                handle.seek(max(0, handle.tell() - 400 * lines))
                return '\n'.join(handle.read().decode(errors='replace').splitlines()[-lines:])
        except OSError:
            return f'(no log yet at {path})'
    args = ['journalctl', '--user', '-u', unit, '-n', str(lines), '--no-pager']
    if follow:
        return subprocess.call(args[:-1] + ['-f'])
    result = run(args, timeout=30)
    return (result.stdout or result.stderr).rstrip()


def hint(action, unit=UNIT_NAME):
    """The command to tell the owner, for restart, start, stop, status or logs."""
    if manager() == 'launchd':
        if unit == UNIT_NAME:
            return 'assistant service ' + {'enable': 'start'}.get(action, action)
        return {'restart': f'launchctl kickstart -k gui/$(id -u)/{label(unit)}', 'start': f'launchctl kickstart gui/$(id -u)/{label(unit)}',
                'enable': f'launchctl bootstrap gui/$(id -u) {definition_path(unit)}',
                'stop': f'launchctl bootout gui/$(id -u)/{label(unit)}', 'status': f'launchctl print gui/$(id -u)/{label(unit)}',
                'logs': f'tail -n 50 {log_path(unit)}'}[action]
    if action == 'logs':
        return f'journalctl --user -u {unit} -n 50'
    if action == 'enable':
        return f'systemctl --user enable --now {unit}'
    return f'systemctl --user {action} {unit}'


def running_as_service():
    """This process is the service, started by systemd or launchd."""
    if manager() == 'launchd':
        return os.environ.get('XPC_SERVICE_NAME', '').startswith(LABEL_PREFIX)
    return bool(os.environ.get('INVOCATION_ID'))


# Units a person sets up by hand from deploy/ (docs/operations.md): never restarted with The Machine. A new cdp-relay
# process means a new Allow prompt in their Chrome; Caddy and the embedding server run no code of the checkout.
BY_HAND = ('cdp-relay.service', 'caddy-machine.service', 'embeddinggemma.service')
UPDATE_UNIT = 'the-machine-update.service'


def unit_program(path):
    """The command line of a systemd unit file (its first ExecStart) or launchd agent (ProgramArguments), [] when unreadable."""
    try:
        if path.suffix == '.plist':
            return [str(p) for p in plistlib.loads(path.read_bytes()).get('ProgramArguments') or []]
        for line in path.read_text().splitlines():
            if line.startswith('ExecStart='):
                return shlex.split(line.removeprefix('ExecStart=').lstrip('-@+!:'))
    except (OSError, ValueError, plistlib.InvalidFileException):
        pass
    return []


def runs_checkout(program, root):
    """A command line that runs a file of the checkout at root (telegram_mirror.py, signal_mirror.py, ...)."""
    root = Path(root).resolve()
    return any(part.startswith('/') and Path(part).resolve().is_relative_to(root) for part in program)


def machine_units(root, base=None):
    """The Machine's other long-running units that run code from the checkout at root: today the Telegram and Signal
    chat mirrors (onboarding.telegram_follow, signal_setup.follow), named after their account, and any later one
    written the same way. Found by their command line. Not The Machine's own service (its restart is the caller's), not
    the daily update (it is what runs an install), not agent jobs (systemd-run units that outlive an update on purpose,
    and not in this folder), not WhatsApp's sync (wacli, a program of its own), and never anything of OpenClaw's. Code
    that changed under them (an update, a merged self-fix) reaches them only through a restart."""
    own = definition_path(UNIT_NAME, base)
    folder = own.parent
    launchd = manager() == 'launchd'
    units = []
    for path in sorted(folder.glob(LABEL_PREFIX + '*.plist' if launchd else '*.service')) if folder.is_dir() else []:
        if path == own:
            continue
        unit = 'the-machine-' + path.stem.removeprefix(LABEL_PREFIX) + '.service' if launchd else path.name
        if unit in (UNIT_NAME, UPDATE_UNIT, *BY_HAND) or 'openclaw' in unit.lower() or unit.startswith('the-machine-job-'):
            continue
        if runs_checkout(unit_program(path), root):
            units.append(unit)
    return units


VERSIONED = re.compile(r'python3\.\d+')


def python(program=None):
    """The Python a unit starts: this one, by its name without a version (/usr/bin/python3, not /usr/bin/python3.12) where
    that is the same Python now. A system upgrade takes the versioned program away and points python3 at the newer one,
    so the unit still starts. Where python3 is another Python (older, or somebody's virtual environment), the name as it
    is."""
    own = Path(program or sys.executable)
    if not VERSIONED.fullmatch(own.name):
        return str(own)
    beside, found = own.with_name('python3'), shutil.which('python3')
    if found and (Path(found).parent.parent / 'pyvenv.cfg').exists():
        found = None
    for name in filter(None, (str(beside), found)):
        try:
            if Path(name).resolve(strict=True) == own.resolve(strict=True):
                return name
        except OSError:
            pass
    return str(own)


def renew_python(unit, base=None):
    """A unit written before python(), or whose Python is gone, starts with python() from now on; the rest of it stays as
    it is. Whether its file changed (systemd and launchd still have to read it again)."""
    path = definition_path(unit, base)
    program = unit_program(path)
    if not program or not VERSIONED.fullmatch(Path(program[0]).name):
        return False
    new = python(program[0]) if Path(program[0]).exists() else python()
    if new == program[0]:
        return False
    text = path.read_text()
    if path.suffix == '.plist':
        path.write_bytes(plistlib.dumps({**plistlib.loads(text.encode()), 'ProgramArguments': [new, *program[1:]]}, sort_keys=False))
    else:
        path.write_text(text.replace(program[0], new, 1))
    return True


def restart_later(unit=UNIT_NAME, delay=5):
    """Restart the service a few seconds from now, from outside its own process. Returns whether it was scheduled."""
    if manager() == 'launchd':
        command = f'sleep {int(delay)}; exec launchctl kickstart -k "$0"'
        target = _target(unit)
    else:
        if shutil.which('systemd-run') and not default_run(['systemd-run', '--user', '--quiet', '--collect', f'--on-active={delay}',
                                                            # on time: a user manager's timers default to a minute's accuracy,
                                                            # which put a new connection's restart 7 to 13 s out instead of 3
                                                            '--timer-property=AccuracySec=100ms', 'systemctl', '--user', 'restart', unit], timeout=20).returncode:
            return True
        command = f'sleep {int(delay)}; exec systemctl --user restart "$0"'
        target = unit
    try:
        subprocess.Popen(['sh', '-c', command, target], start_new_session=True,
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except OSError:
        return False


def trim_log(unit=UNIT_NAME, keep=1024 * 1024):
    """launchd never rotates a log: at start, a log past LOG_LIMIT keeps only its last `keep` bytes."""
    if manager() != 'launchd' or not running_as_service():
        return
    path = log_path(unit)
    try:
        if path.stat().st_size <= LOG_LIMIT:
            return
        with path.open('rb') as handle:
            handle.seek(-keep, 2)
            tail = handle.read()
        with path.open('r+b') as handle:  # in place: launchd keeps appending to the same open file
            handle.write(tail)
            handle.truncate()
    except OSError:
        pass


def gateway_restart_hint(units):
    """The one command that restarts the OpenClaw Gateway here; `units`: its systemd user units, when it has any."""
    return f'systemctl --user restart {units[0]}' if units else 'openclaw gateway restart'


def model_runtime(openclaw, run=default_run, tries=2):
    """Whether the running OpenClaw Gateway can run models: True; None when no Gateway answers (nothing to judge);
    False when it answers but cannot list its models. OpenClaw 2026.11.2 is left like that by a plugin swap it could
    neither finish nor roll back: `models.list` and every model call answer UNAVAILABLE ("runtime owner was not
    published") until the plugin reloads cleanly or the Gateway restarts. One CLI call, no model turn."""
    for attempt in range(tries):
        result = run([openclaw, 'gateway', 'call', 'models.list', '--json', '--timeout', '30000', '--params', '{"view":"configured"}'], timeout=60)
        if result.returncode == 0:
            return True
        health = run([openclaw, 'gateway', 'health', '--json', '--timeout', '20000'], timeout=60)
        try:
            live = json.loads(health.stdout or '{}')
        except ValueError:
            live = None
        if not (isinstance(live, dict) and live.get('ok')):
            return None
        if attempt + 1 < tries:  # a Gateway still applying a plugin step refuses calls for a moment
            time.sleep(float(os.environ.get('ASSISTANT_PLUGIN_RETRY_WAIT', 5)))
    return False


def took_accounts(config, account_ids):
    """Whether the running service took config.json's accounts without a restart (App.follow_config): these, added or
    signed in again, and any changed or removed (none named: a removal, Work or Personal). A restart leaves the
    dashboard waiting, and the account page's connect came back to "Can't reach your Machine" (2026-11-10). An older
    service, a changed setting or anything else it cannot take live: False, and it restarts as before. account_ids
    read now, whatever error they were waiting out: a sign-in again may change only its grant, not config.json."""
    try:
        token = Path(config['credentials']['api-token']).expanduser().read_text().strip()
        request = urllib.request.Request(f"http://127.0.0.1:{config.get('port', 8787)}/api/action",
                                         data=json.dumps({'action': 'accounts_follow', 'args': {'signed_in': list(account_ids)}}).encode(),
                                         headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json',
                                                  'X-Assistant-Client': 'local-cli'})
        with urllib.request.urlopen(request, timeout=10) as response:
            answer = json.loads(response.read())
        live = answer.get('accounts')
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return False
    return answer.get('taken') is True and isinstance(live, list) and set(account_ids) <= set(live)
