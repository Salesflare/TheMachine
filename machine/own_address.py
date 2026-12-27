"""Whether a tool server in OpenClaw's settings (`mcp.servers`) is this Machine itself: someone who chats with their own OpenClaw can add
The Machine there (docs/ai-connections.md, From OpenClaw). Our own runs never use it: they have The Machine's tools already, and by that way
a to-do's run could do what waits for the owner's OK in its own. The same for the skills that go with it (claude-plugin/skills/): they are
for the owner's own chats, and our runs have their own rules."""
import contextlib
import ipaddress
import json
import os
import re
import socket
import urllib.parse
from pathlib import Path

LAYER = 0
NAME = 'the-machine'  # what the command in Settings, Apps calls it
DOMAIN = 'mcp.themachine.computer'  # the shared address for AIs, and each Machine's own as <name>.<this>
known = {}  # what the account said last of this Machine's name there (App.ai_reach): 'name', and 'other': the name is another Machine's


def local(config):
    """The address on this computer itself, for a program that runs here too."""
    return f"http://127.0.0.1:{(config or {}).get('port') or 8787}/mcp"


SKILL_SIGN = 'https://themachine.computer/help/ai-connections'  # in each of those skills (openclaw-plugin/review-recovery.ts looks for it too)
VARIABLE = re.compile(r'\$\{([A-Za-z_][A-Za-z0-9_]*)(?::-([^}]*))?\}')


def state():
    """OpenClaw's own folder."""
    return Path(os.environ.get('OPENCLAW_STATE_DIR', '').strip() or Path.home() / '.openclaw').expanduser()


def variables():
    """What ${NAME} may stand for in OpenClaw's settings: this program's environment, then OpenClaw's own .env."""
    found = {}
    with contextlib.suppress(OSError):
        for line in (state() / '.env').read_text(encoding='utf-8').splitlines():
            name, equals, value = line.strip().removeprefix('export ').partition('=')
            if equals and not name.startswith('#'):
                found[name.strip()] = value.strip().strip('"\'')
    return {**found, **os.environ}


def _here(host):
    """Whether a program that connects to this host reaches this computer itself, however the address is written (0x7f.1, 2130706433)."""
    if host == 'localhost' or host.endswith('.localhost'):
        return True
    try:
        at = ipaddress.ip_address(socket.inet_aton(host)) if re.fullmatch(r'[0-9a-fx.]+', host) else ipaddress.ip_address(host)
    except (OSError, ValueError):
        return False
    at = getattr(at, 'ipv4_mapped', None) or at
    return at.is_loopback or at.is_unspecified


def ours(config, server, name=''):
    """By its address, with its ${NAME}s filled in, or by the name our command gives it. An address for AIs counts as ours until the
    account says it is another Machine's."""
    config, url = config or {}, str((server or {}).get('url') or '')
    if '${' in url:
        there = variables()
        url = VARIABLE.sub(lambda m: there.get(m[1]) or m[2] or '', url)
    try:
        link = urllib.parse.urlsplit(url.strip())
        host, port = (link.hostname or '').lower().rstrip('.'), link.port or (80 if link.scheme.lower() == 'http' else 443)
    except ValueError:
        return False
    if host == DOMAIN or host.endswith('.' + DOMAIN):
        label = host[:-len(DOMAIN)].rstrip('.')
        if config.get('manage_url'):
            return label in ('', str(config.get('dashboard_host') or '').split('.', 1)[0].lower())
        return not known.get('other') and (not label or not known.get('name') or label == known['name'])
    if _here(host):
        return str(port) == str(config.get('port') or 8787) or name == NAME
    asked = f'{host}:{port}' if port != 443 else host
    return name == NAME or asked in {str(h).lower().removesuffix(':443') for h in (config.get('dashboard_host'), *(config.get('dashboard_aliases') or ())) if h}


def asked_here(headers):
    """Whether a program on this computer asked, at its own address: no web page (Origin), and nothing passed on by Tailscale or a proxy."""
    return bool(re.fullmatch(r'(127\.0\.0\.1|localhost|\[::1\])(:\d+)?', headers.get('Host') or '')) \
        and not any(headers.get(h) for h in ('Origin', 'Forwarded', 'X-Forwarded-For', 'X-Forwarded-Host', 'Tailscale-User-Login'))


def from_plugins(folder):
    """{name: its settings} of the tool servers that plugins installed in OpenClaw bring along: our Claude plugin has one. They aren't in
    openclaw.json. folder: OpenClaw's own."""
    found = {}
    for file in sorted([*folder.glob('extensions/*/.mcp.json'), *folder.glob('extensions/*/mcp.json')]):
        with contextlib.suppress(OSError, ValueError, AttributeError):
            said = json.loads(file.read_text(encoding='utf-8'))
            found.update({str(n): s for n, s in (said.get('mcpServers') or {}).items() if isinstance(s, dict)})
    return found


def our_skill(file):
    """Whether this SKILL.md is one of the skills that go with this connection, wherever it was installed from."""
    try:
        return SKILL_SIGN in Path(file).read_text(encoding='utf-8', errors='replace')
    except OSError:
        return False
