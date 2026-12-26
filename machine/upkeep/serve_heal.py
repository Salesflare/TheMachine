"""The dashboard's :8443 tailscale serve entry, put back when another tool dropped it.

A tool that replaces the whole Serve config drops the entry setup made (onboarding.serve_command), and the installed
phone app, which opens that address, goes offline. Only an entry this Machine knows it had is put back: setup records
the one it made (and a No, which keeps it off), and an install from before records the :8443 entries it sees proxying to
the dashboard. The retention worker calls heal() every ten minutes; `assistant doctor` shows missing(). Only those
entries are ever added: no other entry is removed or replaced, a :8443 held by anything is left alone, nothing happens
when Serve's state can't be read, and a hosted Machine is never touched. `"dashboard_serve_heal": false` in config.json
turns it off.
"""
import json
import logging
import time

import onboarding
from machine import portable

GAP = 3600  # at most one try an hour
STATE = 'dashboard-serve.json'  # in the data directory: {"on": bool, "paths": [mount, ...]}
_LAST = {'at': 0.0}
LOG = logging.getLogger('personal-assistant')


def status():
    """`tailscale serve status --json` as a dict ({} for an empty Serve config), or None when it can't be read: no
    tailscale, an error, a blank or odd answer. None never counts as a free port."""
    tailscale = portable.tailscale()
    result = onboarding.run([tailscale, 'serve', 'status', '--json'], timeout=15) if tailscale else None
    if not result or result.returncode or not (result.stdout or '').strip():
        return None
    try:
        found = json.loads(result.stdout)
    except ValueError:
        return None
    return {} if found is None else found if isinstance(found, dict) else None


def _state_path(config):
    return onboarding.data_dir(config) / STATE if config.get('database') else None


def recorded(config):
    try:
        found = json.loads(_state_path(config).read_text())
    except (AttributeError, OSError, ValueError):
        return None
    return found if isinstance(found, dict) else None


def record(config, paths):
    """Setup's answer: the mounts it made on :8443 (a list), or False when the owner said No."""
    path = _state_path(config)
    if path:
        onboarding.write_private(path, json.dumps({'on': bool(paths), 'paths': list(paths or [])}))


def seen(config, found):
    """The mounts on :8443 that proxy to this dashboard (the port in config), in Serve's order."""
    port, paths = str(config.get('port', 8787)), []
    for host, web in ((found or {}).get('Web') or {}).items():
        for path, handler in ((web or {}).get('Handlers') or {}).items() if str(host).endswith(':8443') else ():
            target = str((handler or {}).get('Proxy', '')).rstrip('/')
            if target.endswith(':' + port) and ('127.0.0.1' in target or 'localhost' in target) and path not in paths:
                paths.append(path)
    return paths


def missing(config, found):
    """The commands that put the recorded :8443 entries back, when Serve (found: status()) has nothing on :8443; else []."""
    state = recorded(config) or {}
    if str(config.get('manage_url') or '').startswith('https://') or config.get('dashboard_serve_heal') is False \
            or not state.get('on') or not isinstance(found, dict) or '8443' in (found.get('TCP') or {}) \
            or any(str(name).endswith(':8443') for name in (found.get('Web') or {})):
        return []
    return [onboarding.serve_command(config, https='8443', path=str(path)) for path in state.get('paths') or [] if str(path).startswith('/')][:4]


def heal(config, clock=time.monotonic):
    """Records an install's own :8443 entries the first time it sees them (no record yet), then puts them back when
    missing() says so, at most once per GAP. Returns the commands it ran."""
    if _LAST['at'] and clock() - _LAST['at'] < GAP or str(config.get('manage_url') or '').startswith('https://'):
        return []
    found = status()
    if recorded(config) is None and seen(config, found):
        record(config, seen(config, found))
    commands = missing(config, found)
    if commands:
        _LAST['at'] = clock()
    for command in commands:
        result = onboarding.run(command, timeout=30)
        if result.returncode:
            LOG.warning('tailscale serve for the dashboard was missing; putting it back failed code=%s', result.returncode)
        else:
            LOG.info('tailscale serve for the dashboard was missing; put back: %s', ' '.join(command[1:]))
    return commands
