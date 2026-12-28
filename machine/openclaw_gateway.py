"""The OpenClaw Gateway's port, and whether it is starting right now.

Every `openclaw` command (bar a few, such as `status` and `health`) starts with a cleanup that takes OpenClaw's database
under its maintenance lock. It backs off only from a Gateway that holds its lifecycle lock, and a starting Gateway holds
none until it binds its port, about 15 s in (2026-11-30 on a desktop: 15.1 s). So a command run meanwhile takes the
lock, and the starting Gateway exits on "offline maintenance" (systemd starts it again). The app's own commands
ask `starting` first, all in one place (machine/openclaw_cli.py): work in the background skips that round, what the owner
waits for waits for the Gateway. The sign-in service waits the same way after it starts the Gateway (credentials/openclaw_side.py).

The port, like OpenClaw finds its own: the Gateway unit's `--port`, else OPENCLAW_GATEWAY_PORT in that unit's
environment, else in ours, else `gateway.port` in openclaw.json, else 18789. The unit's environment is read for that one
number only: nothing else of it is kept, logged or returned.

On a Mac the Gateway is OpenClaw's LaunchAgent, `ai.openclaw.gateway` or `ai.openclaw.<profile>`, and `launchctl print` says how it is.
Its start is the age of its process there. Starting and stopping it: machine/openclaw_switch.py."""
import http.client
import json
import os
import plistlib
import re
import socket
import subprocess
import sys
import time
from pathlib import Path

from machine import openclaw_off

LAYER = 0  # the Gateway's port and start, read only

DEFAULT_PORT = 18789
AGENT = 'ai.openclaw.gateway'  # its LaunchAgent on a Mac, from OpenClaw's own documentation (docs/gateway/index.md)
READY = 90  # seconds a started Gateway may take to accept connections; after that it counts as up (or broken), not starting
LOOP = 3  # systemd restarted it this often since its last start by hand: crash-looping, not starting
POLL = 2
_PORT = re.compile(r'--port[= ](\d{1,5})\b')
_ENV_PORT = re.compile(r'(?:^|\s)"?OPENCLAW_GATEWAY_PORT=(\d{1,5})\b')


def _port(text, pattern):
    found = pattern.search(text or '')
    port = int(found.group(1)) if found else 0
    return port if 0 < port < 65536 else None


def launchd():
    """As machine/setup/service.py manager(), which this module can't load."""
    return (os.environ.get('ASSISTANT_SERVICE_MANAGER', '').strip().lower() or {'darwin': 'launchd'}.get(sys.platform)) == 'launchd'


def _agent(label):
    """{'args', 'port'} of a LaunchAgent, {} when it can't be read. Of its environment only the port is looked at."""
    path = Path(os.environ.get('HOME') or Path.home()) / 'Library/LaunchAgents' / f'{label}.plist'
    try:
        found = plistlib.loads(path.read_bytes())
        return {'args': [str(a) for a in found.get('ProgramArguments') or []], 'port': str((found.get('EnvironmentVariables') or {}).get('OPENCLAW_GATEWAY_PORT') or '')}
    except (OSError, ValueError, AttributeError, TypeError, plistlib.InvalidFileException):
        return {}


def _agents():
    """The labels of OpenClaw's own LaunchAgents that run a Gateway: not its node, nor a tunnel the owner made."""
    folder = Path(os.environ.get('HOME') or Path.home()) / 'Library/LaunchAgents'
    labels = sorted(path.stem for path in folder.glob('ai.openclaw.*.plist'))
    return [label for label in labels if label == AGENT or 'gateway' in _agent(label).get('args', ())]


def _shown(run, label):
    """show() on a Mac. One that is loaded but has no process is started again by launchd, so it counts as starting again."""
    try:
        out = run(['launchctl', 'print', f'gui/{os.getuid()}/{label}'], capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.SubprocessError):
        return {}
    agent = _agent(label)
    state = {'ActiveState': 'inactive'} if out.returncode else {'ActiveState': 'active'} if re.search(r'^\s*state = running\s*$', out.stdout or '', re.M) \
        else {'ActiveState': 'activating', 'SubState': 'auto-restart'}
    pid = re.search(r'(?:^|\s)pid = (\d{1,10})\b', out.stdout or '')
    if pid and state['ActiveState'] == 'active':
        state['ActiveEnterTimestampMonotonic'] = _began(run, pid[1])
    return {**state, 'ExecStart': ' '.join(agent.get('args', ())), 'Environment': f"OPENCLAW_GATEWAY_PORT={agent.get('port', '')}"}


def _began(run, pid):
    """When this process started, in systemd's own words: microseconds on this computer's own clock. '0' when nobody says."""
    try:
        said = run(['ps', '-o', 'etime=', '-p', pid], capture_output=True, text=True, timeout=15).stdout or ''
    except (OSError, subprocess.SubprocessError):
        return '0'
    age = re.fullmatch(r'\s*(?:(?:(\d+)-)?(\d+):)?(\d+):(\d+)\s*', said)  # [[days-]hours:]minutes:seconds
    if not age:
        return '0'
    days, hours, minutes, seconds = (int(part or 0) for part in age.groups())
    return str(max(1, int((time.monotonic() - (((days * 24 + hours) * 60 + minutes) * 60 + seconds)) * 1e6)))


def units(run=subprocess.run):
    """Every systemd user unit that can be the Gateway: those with openclaw and gateway in their name, else with openclaw. On a Mac the labels
    of its LaunchAgents."""
    if launchd():
        return _agents()
    try:
        listed = run(['systemctl', '--user', 'list-unit-files', '--type=service', '--no-legend', '--plain', '*openclaw*'],
                     capture_output=True, text=True, timeout=15).stdout or ''
    except (OSError, subprocess.SubprocessError):
        return []
    found = sorted({u for u in listed.split() if u.endswith('.service')})
    return [u for u in found if 'gateway' in u] or found


def unit(run=subprocess.run):
    """The Gateway's systemd user unit (a service with openclaw in its name, a gateway one first) or LaunchAgent, or None."""
    return next(iter(units(run)), None)


def show(run=subprocess.run, name=None):
    """{property: value} of the Gateway unit for the few properties read here; {} without systemd or a unit."""
    name = name or unit(run)
    if not name:
        return {}
    if launchd():
        return _shown(run, name)
    try:
        out = run(['systemctl', '--user', 'show', name, '-p', 'ActiveState', '-p', 'SubState', '-p', 'NRestarts',
                   '-p', 'ActiveEnterTimestampMonotonic', '-p', 'StateChangeTimestampMonotonic', '-p', 'ExecStart',
                   '-p', 'Environment'], capture_output=True, text=True, timeout=15).stdout or ''
    except (OSError, subprocess.SubprocessError):
        return {}
    return dict(line.split('=', 1) for line in out.splitlines() if '=' in line)


def state_dir(config):
    """OpenClaw's state folder: from `openclaw_state` in config.json (<state>/state/openclaw.sqlite), else
    OPENCLAW_STATE_DIR, else ~/.openclaw."""
    shared = (config or {}).get('openclaw_state')
    if shared:
        return Path(shared).expanduser().parent.parent
    own = os.environ.get('OPENCLAW_STATE_DIR', '').strip()
    return Path(own).expanduser() if own else Path.home() / '.openclaw'


def port(config, run=subprocess.run, props=None):
    """The port the Gateway listens on (see the module's note for the order)."""
    props = show(run) if props is None else props
    found = _port(props.get('ExecStart'), _PORT) or _port(props.get('Environment'), _ENV_PORT)
    if found:
        return found
    own = os.environ.get('OPENCLAW_GATEWAY_PORT', '').strip()
    if own.isdigit() and 0 < int(own) < 65536:
        return int(own)
    path = os.environ.get('OPENCLAW_CONFIG_PATH', '').strip() or state_dir(config) / 'openclaw.json'
    try:
        found = (json.loads(Path(path).expanduser().read_text()).get('gateway') or {}).get('port')
    except (OSError, ValueError, AttributeError):
        found = None
    return found if type(found) is int and 0 < found < 65536 else DEFAULT_PORT


def accepts(number, timeout=1):
    """Whether something accepts connections on the loopback port now."""
    try:
        with socket.create_connection(('127.0.0.1', number), timeout=timeout):
            return True
    except OSError:
        return False


def up(number, timeout=2):
    """Whether the Gateway on this port is done starting. It opens its port halfway: a change of its settings before the end makes it
    exit too (2026-12-28, by an update of ours). `coreReady` stays true when only a channel of theirs is down. Anything else that
    answers, an older OpenClaw too, is up."""
    if not accepts(number):
        return False
    ask = http.client.HTTPConnection('127.0.0.1', number, timeout=timeout)
    try:
        ask.request('GET', '/readyz')
        found = json.loads(ask.getresponse().read(20_000))
        return not (isinstance(found, dict) and found.get('coreReady') is False)
    except TimeoutError:
        return False  # busy starting; `starting` stops asking after READY seconds
    except (OSError, ValueError, http.client.HTTPException):
        return True
    finally:
        ask.close()


def running(config, run=subprocess.run):
    """Whether the Gateway runs here or is starting."""
    props = show(run)
    return props.get('ActiveState') in ('active', 'activating', 'reloading') or accepts(port(config, run, props))


def gone(config, run=subprocess.run):
    """Whether OpenClaw is off here on purpose and its Gateway really stopped: then nothing of it can start the assistant's browser,
    or has it in its panel. A Gateway that only doesn't answer may come back, so that is no."""
    return openclaw_off.on(config) and not openclaw_off.lean(config) and not running(config, run)


def _seconds(props, key):
    try:
        return int(props.get(key) or 0) / 1e6
    except ValueError:
        return 0


def starting(config, run=subprocess.run, ready=None, now=None):
    """True while the Gateway unit is starting: activating, or active and not yet done with it (up), for less than
    READY seconds since that state began. Never for a crash loop: not between systemd's restarts (SubState
    auto-restart: nothing runs then) and not once systemd restarted it LOOP times since its last start by hand, so a
    broken Gateway never holds the app's commands back (a real sign-out still reaches the owner). False without systemd
    or a unit (the caller runs as before). `ready`/`now`: tests pass fakes (the port check; CLOCK_MONOTONIC seconds)."""
    props = show(run)
    state = props.get('ActiveState')
    if state not in ('active', 'activating', 'reloading') or props.get('SubState') == 'auto-restart':
        return False
    restarts = props.get('NRestarts') or '0'
    if not restarts.isdigit() or int(restarts) >= LOOP:
        return False
    since = _seconds(props, 'ActiveEnterTimestampMonotonic' if state == 'active' else 'StateChangeTimestampMonotonic')
    if not since or (time.monotonic() if now is None else now) - since >= READY:
        return False
    return state != 'active' or not (ready or (lambda: up(port(config, run, props))))()


def wait(config, within=READY, run=subprocess.run, sleep=time.sleep, clock=time.monotonic, ready=None, now=None):
    """Seconds spent waiting while the Gateway starts (at most `within`), or None when it is still starting then."""
    begun = clock()
    while starting(config, run, ready, now() if now else None):
        if clock() - begun >= within:
            return None
        sleep(POLL)
    return clock() - begun


if __name__ == '__main__':  # the hosted agent runs this before its own `openclaw` commands: 0 once no start is under way
    raise SystemExit(0 if wait({}) is not None else 1)
