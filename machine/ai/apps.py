"""Apps for connected AIs: The Machine's own cards drawn inside Claude and ChatGPT (MCP Apps, the open standard
io.modelcontextprotocol/ui; docs/ai-connections.md, Apps).

A host that supports it reads a tool's _meta.ui.resourceUri in tools/list, fetches that ui:// resource once (one
self-contained HTML page), and shows the tool's result in it, in a sandboxed frame. The page talks only to the host,
over postMessage (apps/bridge.js): it gets the result, and its buttons call this Machine's own tools through the host,
on the same connection, so every check, limit, Activity line and Undo is the tool's as when the AI calls it. The page
has no token, no address and no network: its CSP is the standard's default with no domains added.

Each app is assembled here from its parts into one page, the way dashboard_parts.py assembles the dashboard: styles
and scripts inlined, nothing fetched. Its URI carries a hash of the page, so a host that keeps the page sees a new
release as a new URI. The parts the dashboard has too (its design tokens, the html`` helper, t() and the to-do's
status words, Do it and Review and send: dashboard/shell-kit-*.js and todos-kit.js) are read from the dashboard's own
files, never copied. Which buttons a to-do has is machine/cards.controls(), as on Telegram (buttons below).

On unless the config says ai_apps: false. With it off, tools/list, initialize and every result are exactly
as before, and resources/* are unknown methods.

A leaf module apart from i18n, locale_prefs and the comment scanner (the pages go out without comments): the App
(machine/app/ai_access.py) builds a Host per request and hands it to ai_access.handle."""
from __future__ import annotations

import hashlib
import html
import json
import logging
import re
from pathlib import Path

from machine import i18n
from machine import locale_prefs
import next_actions
from machine.web import comments

ROOT = Path(__file__).resolve().parents[2]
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
        'parts': (TOKENS, 'apps/app.css', 'apps/todos.css', 'dashboard/shell-kit-html.js', 'dashboard/shell-kit-i18n.js',
                  'dashboard/todos-kit.js', 'dashboard/todos-code.js', ('dashboard/events-send-cancel.js', 'todo-send-words'),
                  ('dashboard/events-sent-where.js', 'todo-sent-words'), 'apps/bridge.js', 'apps/todos.js'),
        'tools': ('list_todos', 'get_todo', 'do_todo', 'ask_for_changes'),
    },
}


def invoking(tool):
    """ChatGPT's short status lines while a tool that draws an app runs, and once it ran (at most 64 characters)."""
    if tool == 'list_todos':
        return i18n.t('Looking at your to-dos'), i18n.t('Your to-dos')
    if tool == 'get_todo':
        return i18n.t('Opening the to-do'), i18n.t('The to-do')
    if tool == 'do_todo':
        return i18n.t('Starting the to-do'), i18n.t('Started the to-do')
    if tool == 'ask_for_changes':
        return i18n.t('Asking for changes'), i18n.t('Asked for changes')
    return None


# The tools whose results carry the to-do app's extras (Host.result_meta): the ones it draws, and the ones its buttons call
META_TOOLS = ('list_todos', 'get_todo', 'do_todo', 'ask_for_changes', 'mark_done', 'snooze_todo', 'dismiss_todo', 'undo_change', 'send_draft')
SEND_TOOLS = ('send_draft',)  # Send in the card (Host.app_tools)
SEND_HOSTS = ('chatgpt',)     # hosts whose docs say _meta never reaches the model (ai_access.CARD_PROVEN)
UNDOABLE = ('do_todo', 'ask_for_changes', 'add_todo_context', 'mark_done', 'snooze_todo', 'dismiss_todo')
# controls()' choices (machine/cards.py) the card has a tool for: Ask for changes only on a prepared result (other is
# Answer on a to-do that asks, and How should I do it instead on one that waits). The rest (Try again, Answer, Undo,
# Unsnooze) are on the to-do in The Machine, which Open in The Machine opens.
VERBS = {'accept': ('do', 'do_todo'), 'other': ('change', 'ask_for_changes'), 'complete': ('done', 'mark_done'),
         'snooze': ('snooze', 'snooze_todo'), 'reject': ('dismiss', 'dismiss_todo')}
CHANGE_PILLS = 4  # of a draft's change pills (next_actions response_options), as chips on the card


def buttons(presentation, row, root):
    """A to-do's buttons on its card in the chat, in controls()' order (presentation: what controls(row, root) gives
    Telegram): Do it, Ask for changes, Mark done, Snooze and Not needed call their tools; a draft's Send is Review and send, which opens
    the draft in The Machine (kind 'review', with its revision: where an in-chat Send would go, confirmed there by the
    owner's own press); a link to the dashboard stays a link. Do it only on a to-do that waits (do_todo's own rule), Ask
    for changes only on a prepared result (ask_for_changes' own rule)."""
    out, seen = [], set()
    for block in (presentation or {}).get('blocks') or ():
        for b in block.get('buttons') or ():
            action, label = b.get('action') or {}, str(b.get('label') or '')
            if action.get('type') == 'url':
                url = str(action.get('url') or '')
                if url.startswith('https://') and root and url.startswith(root):
                    out.append({'kind': 'link', 'label': label, 'url': url})
                continue
            choice = str(action.get('value') or '').rpartition(':')[2]
            revision = re.fullmatch(r'(?:confirm|send)_(.+)', choice)
            if revision and root:
                out.append({'kind': 'review', 'label': label, 'revision': revision.group(1),
                            'url': f"{root}#send={row['id']}&revision={revision.group(1)}"})
                continue
            verb = VERBS.get(choice)
            if not verb or verb[0] in seen or (verb[0] == 'do' and row.get('status') != 'pending') or \
                    (verb[0] == 'change' and (row.get('status') != 'prepared' or label != i18n.t('Ask for changes'))):
                continue
            seen.add(verb[0])
            if verb[0] == 'do' and label == i18n.t('Do it'):  # Telegram's plain Do it: the to-do's own name for it
                steps = row.get('next_actions')
                label = i18n.t(row.get('do_label') or next_actions.do_label(
                    steps if steps is not None else next_actions.visible_actions(row.get('next_action'), for_todo=True)))
            out.append({'kind': verb[0], 'tool': verb[1], 'label': label})
    return out


def todo_metadata(app, connection, tool, result, *, listing):
    """What only the to-do app's page reads on a result (Host.result_meta): for each to-do in it, its buttons
    as controls() in machine/cards.py gives them on Telegram, mapped to the tools that do the same (buttons),
    its snooze choices and where Open in The Machine goes. Never what the AI needs: content and structuredContent stay
    whole without it."""
    from machine import ai_access
    from machine.cards import controls, snooze_choices, todo_section
    from machine.delivery.deliver import CARD_ROWS, shown_rows
    if tool not in META_TOOLS or not isinstance(result, dict):
        return None
    ids = [str(x.get('id')) for x in result.get('todos') or () if isinstance(x, dict)] or ([str(result['id'])] if result.get('id') else [])
    root, todos = app.ai_issuer() or '', {}
    with app.store.connect() as db:
        for row in db.execute(shown_rows(db, CARD_ROWS), (json.dumps(ids),)).fetchall():
            row = dict(row)
            row.update(app.store.suggestion_result(row, db))
            changeable = app.ai_changeable(row)  # ask_for_changes' own rule: no email draft, no button
            card_buttons = [b for b in buttons(controls(row, root), row, root) if b['kind'] != 'change' or (changeable and not app.ai_hides(changeable))]
            section = result.page_sections[row['id']] if listing else todo_section(row)
            todos[row['id']] = {'status': row['status'], 'section': section, 'buttons': card_buttons,
                                'press': ai_access.press_token(connection['id'], row['id']),
                                'seen': app.ai_todo_stamp(row),
                                'undo': tool in UNDOABLE,  # right after its own change: Undo on the card
                                'changes': change_pills(changeable),  # Ask for changes' chips
                                'snooze': [{'option': o, 'label': label} for o, label in snooze_choices(app.is_work(row.get('account_ids')))],
                                'open': app.ai_link(row['id'])}
            sendable = app.ai_sendable(row) if ai_access.host_kind(db, connection) in SEND_HOSTS else None
            if sendable:  # Send in the card: this exact draft, on the owner's press only (ai_access.send_token)
                todos[row['id']]['send'] = {'revision': sendable['revision'], 'label': i18n.t(next_actions.label(sendable)),
                                            'token': ai_access.send_token(connection['id'], row['id'], sendable['revision']),
                                            # what goes under the text the card shows, as the Telegram card says it
                                            'also': [x for x, on in ((i18n.t('+ your signature'), sendable.get('signature')),
                                                                     (i18n.t('+ the email it answers, quoted'), sendable.get('quote'))) if on]}
            if not listing:
                card = todos[row['id']]
                draft = app.ai_draft_action(row['next_action'])
                step = next((a for a in row.get('next_actions', ()) if draft and a['revision'] == draft.get('revision')), None)
                delivery = (step or {}).get('state')
                own = app.ai_card_send(db, connection['id'], row['id'], held=False, revision=draft.get('revision') if draft else None)
                if not draft and result.get('draft', {}).get('sent'):
                    delivery = {'status': 'sent'}
                if own:
                    delivery = delivery or dict(own)
                    if own['undo_until']:
                        card.update(undo=True, undo_until=own['undo_until'])
                if delivery:
                    error = ai_access.readable(str(delivery.get('error') or ''))[:300] if own else ''
                    card['delivery'] = {k: delivery[k] for k in ('status', 'snooze_status', 'retry_ok', 'owner_cancelled') if k in delivery}
                    if error and not ai_access.has_code(error):
                        card['delivery']['error'] = error
                    if delivery.get('snooze_status') == 'send_unconfirmed':
                        card['delivery']['snooze_error'] = delivery['snooze_error']
                    if card['delivery']['status'] == 'sent' and result.get('draft'):
                        card['whole'] = True
                if ai_access.host_kind(db, connection) in SEND_HOSTS and own:
                    card['whole'] = True
    return {'todos': todos, 'refresh': True, **({'sections': result.sections} if listing else {})}


def catalog(lang):
    """The words the pages say (every literal in their scripts that is a catalog key), in lang: {'lang', 'cat', 'en'},
    as the dashboard's I18N has them (en: English plural forms), plus the whole Review and send labels reviewSend looks
    up. A few KB, never the whole catalog."""
    if lang not in _WORDS:
        en = i18n.catalog('en')
        keys = sorted({k for _, page in built().values() for k in re.findall(r"'((?:[^'\\\n]|\\.)*)'", page) if k in en}
                       | {k for k in en if k.startswith('Review and send')})  # reviewSend's whole labels (todos-kit.js)
        theirs = i18n.catalog(lang) if lang != 'en' else {}
        _WORDS[lang] = {'lang': lang, 'cat': {k: theirs[k] for k in keys if k in theirs},
                        'en': {k: en[k] for k in keys if isinstance(en[k], dict)}}
    return _WORDS[lang]


_WORDS = {}


APP_META = 'the-machine/app'  # a result's _meta key for what only the page reads
CLAUDE_DOMAIN = 'claudemcpcontent.com'
CHATGPT_DOMAIN = 'https://themachine.computer'


def on(config):
    return (config or {}).get(FLAG) is not False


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
        (styles if kind == 'css' else scripts).append(comments.clean(f'app.{kind}', text))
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

    def __init__(self, kind, address, open_origin=None, extras=None):
        self.kind, self.address, self.open_origin, self.extras = kind, address, open_origin, extras
        # the tools only the card calls (ai_access.APP_ONLY): Send on a draft, only where the host keeps _meta (its
        # token) from its model, as ChatGPT's Apps SDK says it does; elsewhere Send opens the draft in The Machine
        self.app_tools = SEND_TOOLS if kind in SEND_HOSTS else ()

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
        alias openai/outputTemplate with its status lines). A tool only the card calls: visibility app, kept from the model."""
        if tool in self.app_tools:
            return {'ui': {'visibility': ['app']}, 'openai/widgetAccessible': True, 'openai/visibility': 'private'}
        if tool == 'add_todo_context':  # ChatGPT passes a chat file as {download_url, file_id, ...} (ai_todo_work.download)
            return {'openai/fileParams': ['file']}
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

    def result_meta(self, connection, tool, result):
        """A result's extras for the to-do app, under the-machine/app: the owner's language and the page's words in it
        (catalog), list totals by section, and each to-do's section, buttons and links (extras: machine.app.ai_access.ai_apps_meta).
        None for any other tool, and when they cannot be read: the AI's answer goes out without them."""
        if tool not in META_TOOLS:
            return None
        try:
            found = self.extras(connection, tool, result) if self.extras else None
        except Exception as error:
            logging.getLogger('personal-assistant').warning('ai card left out tool=%s error=%s', tool, type(error).__name__)
            return None
        return {APP_META: {'i18n': catalog(locale_prefs.language()), **(found or {})}}


def change_pills(draft):
    """The short changes the draft offers as chips (its response_options.change_pills, as the dashboard's changePills
    shows them), at most CHANGE_PILLS: each one's text is the change asked for. draft: machine.app.ai_access.ai_changeable's, or None."""
    options = (draft or {}).get('response_options')
    pills = options.get('change_pills') if isinstance(options, dict) else None
    return [str(p['text'])[:80] for p in pills or () if isinstance(p, dict) and str(p.get('text') or '').strip()][:CHANGE_PILLS]
