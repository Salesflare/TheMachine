"""Whether a tool server in OpenClaw's settings (`mcp.servers`) is this Machine itself: someone who chats with their own OpenClaw can add
The Machine there (docs/ai-connections.md, From OpenClaw). Our own runs never use it: they have The Machine's tools already, and by that way
a to-do's run could do what waits for the owner's OK in its own."""
import urllib.parse

LAYER = 0
NAME = 'the-machine'  # what the command in Settings, Apps calls it
DOMAIN = 'mcp.themachine.computer'  # the shared address for AIs, and each Machine's own as <name>.<this>
known = {}  # what the account said last of this Machine's name there (App.ai_reach): 'name', and 'other': the name is another Machine's


def local(config):
    """The address on this computer itself, for a program that runs here too."""
    return f"http://127.0.0.1:{(config or {}).get('port') or 8787}/mcp"


def ours(config, server, name=''):
    """By its address, or by the name our command gives it. An address for AIs counts as ours until the account says it is another Machine's."""
    config = config or {}
    try:
        link = urllib.parse.urlsplit(str((server or {}).get('url') or ''))
        host, port = (link.hostname or '').lower().rstrip('.'), link.port
    except ValueError:
        return False
    if host == DOMAIN or host.endswith('.' + DOMAIN):
        label = host[:-len(DOMAIN)].rstrip('.')
        if config.get('manage_url'):
            return label in ('', str(config.get('dashboard_host') or '').split('.', 1)[0].lower())
        return not known.get('other') and (not label or not known.get('name') or label == known['name'])
    if host in ('localhost', '::1') or host.startswith('127.'):
        return str(port) == str(config.get('port') or 8787) or name == NAME
    asked = f'{host}:{port}' if port and port != 443 else host
    return name == NAME or asked in {str(h).lower().removesuffix(':443') for h in (config.get('dashboard_host'), *(config.get('dashboard_aliases') or ())) if h}
