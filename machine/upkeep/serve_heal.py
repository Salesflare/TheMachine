"""The dashboard's :8443 tailscale serve entry, put back when another tool dropped it.

A tool that replaces the whole Serve config drops the entry setup made (onboarding.serve_command), and the installed
phone app, which opens that address, goes offline. The retention worker calls heal() every ten minutes; `assistant
doctor` shows missing(). Only that one entry is ever added: no other entry is removed or replaced, a :8443 held by
anything is left alone, and a hosted Machine is never touched.
"""
import json
import logging
import time

import onboarding
import portable

GAP = 3600  # at most one try an hour
_LAST = {'at': 0.0}
LOG = logging.getLogger('personal-assistant')


def missing(config):
    """The command that puts the dashboard's tailnet address on :8443 back in tailscale serve, when the config names
    one (dashboard_host or dashboard_aliases) and Serve has nothing on that port any more; else None."""
    if str(config.get('manage_url') or '').startswith('https://') or not portable.tailscale():
        return None
    aliases = config.get('dashboard_aliases') if isinstance(config.get('dashboard_aliases'), list) else []
    own = str(config.get('dashboard_host') or '').lower()
    host = next((h for h in [own, *(str(a).lower() for a in aliases)] if h.endswith('.ts.net:8443')), None)
    if not host:
        return None
    result = onboarding.run([portable.tailscale(), 'serve', 'status', '--json'], timeout=15)
    if result.returncode:
        return None  # tailscale not answering: nothing is known, nothing is added
    try:
        status = json.loads(result.stdout or '{}')
    except ValueError:
        return None
    if not isinstance(status, dict) or '8443' in (status.get('TCP') or {}) \
            or any(str(name).endswith(':8443') for name in (status.get('Web') or {})):
        return None
    # the path the page there names as its base (machine/web/serving.py dashboard_base): an alias's is its own
    path = config.get('dashboard_path', '/') if host == own else config.get('dashboard_alias_path', '/assistant/')
    return onboarding.serve_command(config, https='8443', path=path)


def heal(config, clock=time.monotonic):
    """Runs missing()'s command, at most once per GAP. Returns the command it ran, or None."""
    if _LAST['at'] and clock() - _LAST['at'] < GAP:
        return None
    command = missing(config)
    if not command:
        return None
    _LAST['at'] = clock()
    result = onboarding.run(command, timeout=30)
    if result.returncode:
        LOG.warning('tailscale serve for the dashboard was missing; putting it back failed code=%s', result.returncode)
    else:
        LOG.info('tailscale serve for the dashboard was missing; put back: %s', ' '.join(command[1:]))
    return command
