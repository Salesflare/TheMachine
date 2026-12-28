"""Which browser a run uses, and starting it when nothing runs: the same one, with the same profile and sign-ins, as a run in
OpenClaw has. Its settings are read from OpenClaw's config, never written.

The signed-in profile is what must not be harmed here. A running browser is always joined. Where OpenClaw is installed, only
OpenClaw starts it, unless it is off on purpose (machine/openclaw_off.py) and its Gateway stopped, or runs for the owner alone: it joins a
Chrome that answers at its address, as we do, so whoever is first starts it. We start Chrome ourselves only
without OpenClaw, on a computer of the owner's own, and only when the profile's own lock says nobody has it. In doubt nothing is
started (Unsure). Lock files are never touched."""
from __future__ import annotations

import contextlib
import ipaddress
import json
import os
import shutil
import socket
import subprocess
import time
import urllib.parse
from pathlib import Path

from machine.agents import jobs as agent_jobs
import portable
from machine.setup.browser_login import browser_cdp
from machine import openclaw_cli, openclaw_gateway, openclaw_off
from machine.credentials import openclaw_side
from machine.browser_control import private_host

LAYER = 3
PROFILE = 'openclaw'
FIRST_PORT = 11  # OpenClaw's own profile without a port: the Gateway's, and this many on
UP = 60          # seconds for Chrome to answer: its first start on a slow Mac took 30. The engine ends a run it hears nothing of for 120
FLAGS = ('--no-first-run', '--no-default-browser-check', '--disable-sync', '--disable-background-networking', '--disable-component-update',
         '--disable-features=Translate,MediaRouter', '--disable-session-crashed-bubble', '--hide-crash-restore-bubble', '--password-store=basic')  # as OpenClaw's
CHROMES = ('google-chrome-stable', 'google-chrome', 'chromium', 'chromium-browser', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
SCREEN = ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY', 'XDG_SESSION_TYPE')  # what a window needs, of the app's own environment
LOOPBACK = ('127.0.0.1', 'localhost', '::1')


class Unsure(Exception):
    """No browser runs here and it isn't sure that starting one is safe."""


class Place:
    """base: its DevTools address. folder: its profile, or None where something else owns the browser (a hosted Machine's
    service, the switch to the owner's Chrome). scripts: whether a run may run its own in a page. attached: the owner starts it."""

    def __init__(self, base, folder=None, chrome=None, headless=False, policy=None, scripts=True, attached=False):
        self.base, self.folder, self.chrome, self.headless, self.policy, self.scripts, self.attached = base, folder, chrome, headless, policy, scripts, attached


def place(config):
    """Where the assistant's browser is, by OpenClaw's config."""
    state = Path(os.environ.get('OPENCLAW_STATE_DIR', '').strip() or Path.home() / '.openclaw').expanduser()
    try:
        said = json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        said = {}
    browser = said.get('browser') if isinstance(said.get('browser'), dict) else {}
    profile = (browser.get('profiles') or {}).get(PROFILE) or {}
    policy, scripts = browser.get('ssrfPolicy'), browser.get('evaluateEnabled') is not False
    outside = profile.get('cdpUrl') or browser.get('cdpUrl')
    if outside:
        if urllib.parse.urlsplit(str(outside)).hostname not in LOOPBACK:
            raise Unsure('The browser in OpenClaw’s settings is on another computer.')
        return Place(str(outside).rstrip('/'), policy=policy, scripts=scripts)
    port = profile.get('cdpPort') or int((said.get('gateway') or {}).get('port') or 18789) + FIRST_PORT
    return Place(f'http://127.0.0.1:{port}', state / 'browser' / PROFILE / 'user-data', profile.get('executablePath') or browser.get('executablePath'),
                 bool(profile.get('headless', browser.get('headless', False))), policy, scripts, bool(profile.get('attachOnly', browser.get('attachOnly', False))))


def answers(base, timeout=2):
    try:
        return isinstance(browser_cdp._http(base, '/json/version', timeout=timeout), dict)
    except browser_cdp.CdpError:
        return False


def held(folder):
    """Whether a Chrome has this profile, by the lock Chrome keeps in it: a link to '<computer>-<process id>'. True too when
    that can't be told."""
    lock = Path(folder) / 'SingletonLock'
    try:
        host, _, pid = os.readlink(lock).rpartition('-')
    except FileNotFoundError:
        return False
    except OSError:
        return True
    if host != socket.gethostname() or not pid.isdigit():
        return True
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False  # left by a Chrome that ended; Chrome itself takes it over
    except OSError:
        pass
    return True


def ready(where, openclaw=None, config=None):
    """Sees that the browser runs. True when we started it and it is ours to close, else False."""
    if answers(where.base, 2 if where.folder else 30):  # a hosted Machine's starts at the first connection
        return False
    if where.folder is None:
        raise Unsure('The Machine’s browser does not answer.')
    if openclaw_off.on(config):
        if not openclaw_off.unused(config) and not openclaw_gateway.gone(config):
            raise Unsure('OpenClaw is off here, but its Gateway still runs, so it may start the browser itself.')
        if where.attached:
            raise Unsure('The owner starts this browser (attachOnly in OpenClaw’s settings).')
    elif openclaw or shutil.which('openclaw'):
        try:
            openclaw_cli.run([openclaw or 'openclaw', 'browser', '--browser-profile', PROFILE, 'start'], capture_output=True, text=True, timeout=90)
        except (OSError, subprocess.SubprocessError):
            raise Unsure('OpenClaw did not start the browser.') from None
        if answers(where.base, 5):
            return False
        raise Unsure('OpenClaw did not start the browser.')
    program = chrome(where)
    if not program or os.name != 'posix':
        raise Unsure('There is no Chrome to start here.')
    where.folder.mkdir(parents=True, exist_ok=True)
    with (where.folder.parent / 'the-machine.lock').open('a') as lock, contextlib.suppress(BlockingIOError):
        portable.lock(lock, blocking=False)
        if held(where.folder):
            raise Unsure('Another Chrome has the assistant’s browser profile, or that can’t be told.')
        begin([program, f'--remote-debugging-port={urllib.parse.urlsplit(where.base).port}', f'--user-data-dir={where.folder}', *FLAGS,
               *(('--headless=new', '--disable-gpu') if where.headless else ()), 'about:blank'])
        if wait(where.base):
            return not looked_at(where, config)
        raise Unsure('Chrome did not start in time.')
    if wait(where.base):  # another run of ours is starting it
        return False
    raise Unsure('Chrome did not start in time.')


def looked_at(where, config):
    """Whether the dashboard opens its own pages in this browser (`browser_cdp_url`: a sign-in, a to-do's page, a search). It starts none, so
    this one stays open then, as OpenClaw leaves its own. `assistant openclaw back` closes it (let_go)."""
    try:
        given = urllib.parse.urlsplit(str((config or {}).get('browser_cdp_url') or ''))
        return given.hostname in LOOPBACK and given.port == urllib.parse.urlsplit(where.base).port
    except ValueError:  # a mistyped address shows nothing
        return False


def begin(line):
    """Chrome started so that it doesn't end with us. Where the app is a systemd service, that takes a unit of its own: in the app's,
    a restart kills Chrome before it has written its sign-ins, and its downloads land in a /tmp only the app sees."""
    if not agent_jobs.can_detach():
        subprocess.Popen(line, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **portable.new_group())
        return
    try:
        started = subprocess.run(['systemd-run', '--user', '--quiet', '--collect', f'--unit=the-machine-browser-{os.urandom(4).hex()}.service',
                                  '--description=The Machine: the assistant’s browser', '--service-type=exec', '--property=TimeoutStopSec=20',
                                  '--property=StandardOutput=null', '--property=StandardError=null',
                                  *(f'--setenv={name}={os.environ[name]}' for name in SCREEN if os.environ.get(name)), '--', *line],
                                 stdin=subprocess.DEVNULL, capture_output=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        raise Unsure('Chrome did not start.') from None
    if started.returncode:
        raise Unsure('Chrome did not start.')


def wait(base):
    until = time.monotonic() + UP
    while time.monotonic() < until:
        if answers(base):
            return True
        time.sleep(0.2)
    return False


def busy(where, closed=()):
    """Whether a page is open in it: another run's, or the owner's. True too when that can't be told. closed: tabs just closed,
    which Chrome still lists for a moment."""
    try:
        return any(url not in ('about:blank', 'chrome://newtab/') for tab, url in browser_cdp.pages(where.base, timeout=5) if tab not in closed)
    except browser_cdp.CdpError:
        return True


def chrome(where):
    """The Chrome to start: the one OpenClaw's settings name, else the first one on this computer. None without one."""
    return where.chrome or next((c for c in map(shutil.which, CHROMES) if c), None)


def can(where):
    """Whether we could start it ourselves here, were OpenClaw off."""
    return bool(where.folder and not where.attached and os.name == 'posix' and chrome(where))


def let_go(where, within=20):
    """The assistant's browser closed before OpenClaw has it again: two programs must never want one profile. False: it still has it."""
    if answers(where.base):
        stop(where)
    until = time.monotonic() + within
    while held(where.folder):
        if time.monotonic() >= until:
            return False
        time.sleep(0.2)
    return True


def stop(where):
    """Ends a Chrome we started, the way its own Quit does, so it writes its sign-ins to disk. Never a kill."""
    with contextlib.suppress(browser_cdp.CdpError, OSError), browser_cdp.Session.browser(where.base, timeout=10) as session:
        session.call('Browser.close')


POLICY = ('allowedHostnames', 'blockedHostnames', 'dangerouslyAllowPrivateNetwork')


def unfollowed(policy):
    """The settings for addresses (browser.ssrfPolicy) we don't follow: an older name (hostnameAllowlist), a range of its own, or the
    stricter check that `dangerouslyAllowPrivateNetwork: false` asks for."""
    if policy is None:
        return []
    if not isinstance(policy, dict):
        return ['ssrfPolicy']
    return sorted(k for k, v in policy.items() if v is not None and (k not in POLICY or k == POLICY[2] and v is not True or k != POLICY[2] and not isinstance(v, list)))


def refused(where, url, commands=False):
    """Why this address isn't opened, or None. As OpenClaw's own check: web pages only, nothing on the owner's network. This
    computer itself only for a run that may start any command here (`commands`), in the assistant's own browser while it runs, and
    not when the settings name a policy (docs/tools/browser/security.md there)."""
    if url == 'about:blank':
        return None
    try:
        parts = urllib.parse.urlsplit(url)
        host = parts.hostname
    except ValueError:
        host = None
    if not host or parts.scheme not in ('http', 'https'):
        return 'Only web pages open here (http or https).'
    if unfollowed(where.policy):
        return 'The owner’s settings limit which addresses open in a way this browser doesn’t follow.'
    policy = where.policy or {}
    if among(host, policy.get('blockedHostnames')):
        return 'That address is blocked in the owner’s settings.'
    if policy.get('dangerouslyAllowPrivateNetwork') is True or among(host, policy.get('allowedHostnames')):
        return None
    if host in LOOPBACK and commands and where.policy is None and where.folder is not None and not where.attached and held(where.folder):
        return None
    if private_host(host) or inside(host):
        return 'That address is on the private network, which the browser does not open.'
    return None


def among(host, names):
    """Whether a list of OpenClaw's names this host: '*.example.com' is every name under it, not example.com itself."""
    names = [str(n).lower().rstrip('.') for n in names or ()]
    host = host.lower().rstrip('.')
    return host in names or any(n.startswith('*.') and host.endswith(n[1:]) for n in names)


def inside(host):
    """Whether a name leads to an address that isn't on the internet."""
    try:
        found = {row[4][0].partition('%')[0] for row in socket.getaddrinfo(host, None)}
    except OSError:
        return False  # the browser says so itself
    return any(not ipaddress.ip_address(address).is_global for address in found)
