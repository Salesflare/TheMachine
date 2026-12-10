"""The Microsoft 365 Copilot agent (microsoft-365-agent/package), zipped as Partner Center and Teams take it: the app
manifest, the declarative agent, its MCP plugin and the two icons at the top of the zip.

  python3 scripts/m365_package.py <out.zip> <auth config id>

The auth config id is the OAuth client registration's id in the Teams Developer Portal (microsoft-365-agent/README.md);
it goes in the plugin's reference_id. The same files and id give the same bytes (fixed dates and order)."""
from __future__ import annotations

import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / 'microsoft-365-agent' / 'package'
FILES = ('manifest.json', 'declarativeAgent.json', 'ai-plugin.json', 'color.png', 'outline.png')
AUTH = '${{THE_MACHINE_AUTH_ID}}'
WHEN = (2026, 1, 1, 0, 0, 0)
# The Agent Store's checks (Microsoft's validation guidelines for agents), as far as files can show them
ICONS = {'color.png': 192, 'outline.png': 32}
NOT_IN_TEXT = re.compile(r'https?://|www\.|\b(?:ignore|reset|new instructions)\b', re.I)
# Partner Center's package check: brand names the publisher doesn't own, in the app's descriptions
OTHER_BRANDS = re.compile(r'\b(?:slack|workplace by facebook|flock|stride|hipchat|hangouts meet|g ?suite)\b', re.I)


def png_size(data):
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        return None
    return struct.unpack('>II', data[16:24])


def problems(folder=FOLDER):
    """What would fail the Store's file checks: [] when none."""
    out = []
    app = json.loads((folder / 'manifest.json').read_text(encoding='utf-8'))
    agent = json.loads((folder / 'declarativeAgent.json').read_text(encoding='utf-8'))
    plugin = json.loads((folder / 'ai-plugin.json').read_text(encoding='utf-8'))
    if not app['name']['short'] == agent['name'] == plugin['name_for_human']:
        out.append('the app, agent and plugin names differ')
    if len(app['name']['short']) > 30 or len(app['name']['full']) > 100:
        out.append('name too long')
    if len(app['description']['short']) > 80 or len(app['description']['full']) > 4000:
        out.append('app description too long')
    if app['description']['short'].rstrip('.') in app['description']['full']:
        out.append('the full description repeats the short one')
    if len(agent['description']) > 1000 or len(agent['instructions']) > 8000:
        out.append('agent description or instructions too long')
    starters = agent.get('conversation_starters') or []
    if not 3 <= len(starters) <= 12:
        out.append('the agent needs 3 to 12 conversation starters')
    texts = [agent['description'], agent['instructions'], plugin['description_for_human'], plugin['description_for_model'],
             app['description']['short']] + [s['text'] for s in starters] + [s.get('title', '') for s in starters]
    out += [f'not allowed in agent text: {m.group(0)!r}' for t in texts for m in [NOT_IN_TEXT.search(t)] if m]
    out += [f'brand name not ours in the app description: {m.group(0)!r}' for t in app['description'].values()
            for m in [OTHER_BRANDS.search(t)] if m]
    if [a['file'] for a in agent.get('actions', [])] != ['ai-plugin.json']:
        out.append('the agent must use ai-plugin.json as its one action')
    if app['copilotAgents']['declarativeAgents'][0]['file'] != 'declarativeAgent.json':
        out.append('the app must point to declarativeAgent.json')
    for name, side in ICONS.items():
        if png_size((folder / name).read_bytes()) != (side, side):
            out.append(f'{name} must be {side}x{side} PNG')
    return out


def pack(out, auth_id, folder=FOLDER):
    if not re.fullmatch(r'[A-Za-z0-9._=-]{8,200}', auth_id or ''):
        raise SystemExit('Give the auth config id from the Teams Developer Portal.')
    found = problems(folder)
    if found:
        raise SystemExit('; '.join(found))
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as box:
        for name in FILES:
            data = (folder / name).read_bytes()
            if name == 'ai-plugin.json':
                data = data.replace(AUTH.encode(), auth_id.encode())
            info = zipfile.ZipInfo(name, WHEN)
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            box.writestr(info, data)
    return out


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    print(pack(sys.argv[1], sys.argv[2]))
