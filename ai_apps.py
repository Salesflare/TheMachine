"""Apps for connected AIs: The Machine's own cards drawn inside Claude and ChatGPT (MCP Apps, the open standard
io.modelcontextprotocol/ui; docs/ai-connections.md, Apps).

A host that supports it reads a tool's _meta.ui.resourceUri in tools/list, fetches that ui:// resource once (one
self-contained HTML page), and shows the tool's result in it, in a sandboxed frame. The page talks only to the host,
over postMessage (apps/bridge.js): it gets the result, and its buttons call this Machine's own tools through the host,
on the same connection, so every check, limit, Activity line and Undo is the tool's as when the AI calls it. The page
has no token, no address and no network: its CSP is the standard's default with no domains added.

Each app is assembled here from its parts into one page, the way dashboard_parts.py assembles the dashboard: styles
and scripts inlined, nothing fetched. Its URI carries a hash of the page, so a host that keeps the page sees a new
release as a new URI. The parts the dashboard has too (its design tokens, and in time the html helper, t() and the
to-do rules) are read from the dashboard's own files, never copied.

Behind the config flag ai_apps (off unless true): with it off, tools/list, initialize and every result are exactly
as before, and resources/* are unknown methods.

A leaf module apart from i18n: the App (ai_app.py) builds a Host per request and hands it to ai_access.handle."""
from __future__ import annotations

import hashlib
import html
import re
from pathlib import Path

import i18n

ROOT = Path(__file__).resolve().parent
FLAG = 'ai_apps'
SCHEME = 'ui'
MIME = 'text/html;profile=mcp-app'
EXTENSION = 'io.modelcontextprotocol/ui'
SIZE_MAX = 40 * 1024  # bytes of one assembled page (dashboard/budgets.json "apps" holds each app's own, at most this)
TOKENS = ('dashboard/base-tokens.css', 'design-tokens')  # the design tokens' block in the dashboard's tokens, as is
# app -> its title, what it shows (for ChatGPT's widget description), its parts in order and the tools it draws.
# A part is a file under the repository, or (file, block) for the lines between "<block>:start" and "<block>:end".
APPS = {
    'todos': {
        'title': 'To-dos',
        'description': "Shows the owner's to-dos as The Machine shows them, with its buttons.",
        'parts': (TOKENS, 'apps/app.css', 'apps/bridge.js', 'apps/todos.js'),
        'tools': ('list_todos', 'get_todo'),
    },
}


def invoking(tool):
    """ChatGPT's short status lines while a tool that draws an app runs, and once it ran (at most 64 characters)."""
    if tool == 'list_todos':
        return i18n.t('Looking at your to-dos'), i18n.t('Your to-dos')
    if tool == 'get_todo':
        return i18n.t('Opening the to-do'), i18n.t('The to-do')
    return None


CLAUDE_DOMAIN = 'claudemcpcontent.com'
CHATGPT_DOMAIN = 'https://themachine.computer'


def on(config):
    return (config or {}).get(FLAG) is True


def _read(part):
    if isinstance(part, tuple):
        name, block = part
        text = (ROOT / name).read_text(encoding='utf-8')
        found = re.search(r'/\* ' + re.escape(block) + r':start\b.*?\*/\n(.*?)/\* ' + re.escape(block) + r':end \*/', text, re.S)
        if not found:
            raise LookupError(name, block)  # no such block in that file
        return found.group(1)
    return (ROOT / part).read_text(encoding='utf-8')


def _page(name, app):
    styles, scripts = [], []
    for part in app['parts']:
        text = _read(part)
        kind = (part[0] if isinstance(part, tuple) else part).rpartition('.')[2]
        closing = '</style' if kind == 'css' else '</script'
        if closing in text.lower():  # would end the inlined element early: a part never says it
            raise RuntimeError(part, closing)
        (styles if kind == 'css' else scripts).append(text)
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(app["title"])}</title>\n<style>\n{"".join(styles)}</style></head>\n'
            f'<body><main id="app" data-app="{html.escape(name)}" aria-busy="true"></main>\n<script>\n{"".join(scripts)}</script></body></html>\n')


_BUILT = {}


def built():
    """{app: (uri, page)} for every app, assembled once per process (a release restarts the service)."""
    if not _BUILT:
        for name, app in APPS.items():
            page = _page(name, app)
            digest = hashlib.sha256(page.encode('utf-8')).hexdigest()[:8]
            _BUILT[name] = (f'{SCHEME}://the-machine/{name}.{digest}.html', page)
    return _BUILT


def drawn_by(tool):
    """The app that draws a tool's result, or None."""
    return next((name for name, app in APPS.items() if tool in app['tools']), None)


class Host:
    """The ui:// resources for one connection (an ai_access resource provider): kind is the AI it is ('claude',
    'chatgpt', 'other'; ai_access.host_kind), address the /mcp address it came to (Claude's frames are served from a
    domain named after it), open_origin the dashboard's address, where Open in The Machine goes."""
    scheme = SCHEME

    def __init__(self, kind, address, open_origin=None):
        self.kind, self.address, self.open_origin = kind, address, open_origin

    def domain(self):
        if self.kind == 'claude' and self.address:
            return hashlib.sha256(self.address.encode('utf-8')).hexdigest()[:32] + '.' + CLAUDE_DOMAIN
        if self.kind == 'chatgpt':
            return CHATGPT_DOMAIN
        return None

    def ui_meta(self):
        """A resource's _meta: the standard's ui (no domains in its CSP: the page fetches nothing), and ChatGPT's own
        names for the same where it still reads them."""
        ui = {'csp': {'connectDomains': [], 'resourceDomains': [], 'frameDomains': [], 'baseUriDomains': []}, 'prefersBorder': True}
        domain = self.domain()
        if domain:
            ui['domain'] = domain
        meta = {'ui': ui}
        if self.kind == 'chatgpt':
            redirect = [self.open_origin] if self.open_origin else []
            meta.update({'openai/widgetPrefersBorder': True,
                         'openai/widgetCSP': {'connect_domains': [], 'resource_domains': [], 'redirect_domains': redirect}})
            if domain:
                meta['openai/widgetDomain'] = domain
        return meta

    def resources(self):
        return [{'uri': uri, 'name': name, 'title': APPS[name]['title'], 'description': APPS[name]['description'],
                 'mimeType': MIME, '_meta': self.ui_meta()} for name, (uri, _) in built().items()]

    def read(self, uri):
        found = next(((name, page) for name, (known, page) in built().items() if known == uri), None)
        if not found:
            return None
        name, page = found
        meta = self.ui_meta()
        if self.kind == 'chatgpt':
            meta['openai/widgetDescription'] = APPS[name]['description']
        return [{'uri': uri, 'mimeType': MIME, 'text': page, '_meta': meta}]

    def tool_meta(self, tool):
        """A tool's _meta in tools/list: the app that draws its result (the standard's ui.resourceUri, and ChatGPT's
        alias openai/outputTemplate with its status lines)."""
        name = drawn_by(tool)
        if not name:
            return None
        uri = built()[name][0]
        meta = {'ui': {'resourceUri': uri, 'visibility': ['model', 'app']}, 'openai/outputTemplate': uri,
                'openai/widgetAccessible': True}
        lines = invoking(tool)
        if lines:
            meta['openai/toolInvocation/invoking'], meta['openai/toolInvocation/invoked'] = (x[:64] for x in lines)
        return meta
