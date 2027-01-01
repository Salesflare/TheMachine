"""What the owner switched off in OpenClaw stays off in our own engine: its switches for web pages and web search, its tool
profile, and its lists of allowed and denied tools (openclaw.json, for the agent our runs use). A setting that limits a tool
in a way we don't follow, or one we don't know, keeps the tool off here, and the run belongs on OpenClaw: `keeps`.

Read only, once a run. OpenClaw's rules: docs/gateway/config-tools/tool-policy.md and docs/tools/exec-approvals.md there."""
from __future__ import annotations

import contextlib
import fnmatch
import json
import os
import shutil
import re
import sqlite3
from pathlib import Path

from machine import feature_flags, openclaw_gateway, openclaw_off
from machine.credentials import openclaw_side
from machine.engine import route
from machine.engine.tools import browser_owner, browser_start, hand_over, lookups, mcp_settings, memory, notes, own_records, search, skill_list
from machine.sources import coding_chats, google_lookup, live_lookup
from machine.sources.reading import CALENDAR_SERVICES, MAIL_SERVICES

LAYER = 3
BROWSER, NO_BROWSER = 'own_loop_browser', 'own_loop_browser is off'  # until our browser tool waits well for an owner who types in it: a to-do that needs one is handed over
AGENT, PLUGIN = 'main', 'personal-assistant-bridge'
FILES, RUNTIME, WEB, MEMORY = ('read', 'write', 'edit', 'apply_patch'), ('exec', 'process', 'code_execution'), ('web_search', 'x_search', 'web_fetch'), ('memory_search', 'memory_get')
BUILT_IN = {*FILES, *RUNTIME, *WEB, *MEMORY, 'browser', 'view_image', 'pdf', 'message', 'tts', 'nodes', 'cron', 'gateway'}
GROUPS = {'group:fs': FILES, 'group:runtime': RUNTIME, 'group:web': WEB, 'group:memory': MEMORY, 'group:ui': ('browser',), 'group:media': ('view_image', 'pdf', 'tts'),
          'group:messaging': ('message',), 'group:nodes': ('nodes',), 'group:automation': ('cron', 'gateway'), 'group:sessions': (), 'group:agents': (),
          'group:openclaw': (*WEB, *MEMORY, 'code_execution', 'browser', 'view_image', 'pdf', 'message', 'tts', 'nodes', 'cron', 'gateway')}
PROFILES = {'full': None, 'minimal': ('gateway',), 'coding': (*FILES, *RUNTIME, *WEB, *MEMORY, 'cron', 'gateway', 'view_image', 'bundle-mcp'),
            'messaging': ('message', 'gateway', 'bundle-mcp')}
SAME = {'bash': 'exec', 'image': 'view_image', 'automations': 'cron'}  # OpenClaw's other names
OURS = {'ls': 'read', 'browser_fast_step': 'browser'}  # ours, for what it goes by there
OWN = ('tool_search', lookups.NAME, notes.NAME, own_records.NAME, hand_over.NAME)  # ours alone: what the run has, the owner's own connections, and giving the to-do to OpenClaw
# Settings that take nothing from a run's tools, or nothing we have
FREE = {'profile', 'allow', 'alsoAllow', 'deny', 'web', 'exec', 'fs', 'sandbox', 'codeMode', 'toolSearch', 'loopDetection', 'media', 'updatePlan', 'agentToAgent', 'sessions',
        'sessions_spawn', 'subagents', 'openclaw', 'github', 'elevated', 'message', 'links', 'experimental'}
FREE_EXEC = {'backgroundMs', 'timeoutSeconds', 'timeoutSec', 'cleanupMs', 'approvalRunningNoticeMs', 'notifyOnExit', 'notifyOnExitEmptySuccess', 'commandHighlighting',
             'applyPatch', 'grantExpiryDays', 'reviewer', 'pathPrepend'}
OPEN_EXEC = {'mode': ('full',), 'security': ('full',), 'ask': ('off',), 'host': ('auto', 'gateway'), 'strictInlineEval': (False,)}
FREE_FETCH = {'enabled', 'provider', 'maxChars', 'maxCharsCap', 'maxResponseBytes', 'timeoutSeconds', 'cacheTtlMinutes', 'maxRedirects', 'readability', 'userAgent', 'firecrawl'}


class Settings:
    """off(name): switched off there. keeps(names): the settings that keep a run with these tools on OpenClaw, by their name only."""

    def __init__(self):
        self.search = ''  # who searches the web for this run (search.by)
        self.tool_servers = []  # the names of those that are on, for tools/mcp.py
        self.notes = False  # a connection whose notes or documents tools/notes.py reads
        self.records = ()  # what tools/own_records.py can look in
        self.lookups = []  # (service, id) of the connections of The Machine's own it can look things up in (tools/lookups.py)
        self.skills = ''  # the skills OpenClaw offers, for the start of a run that has `read` (tools/skill_list.py)
        self.skills_there = []  # and the names of those only OpenClaw can open
        self.lends = []  # those with variables or a key of their own, for the run's commands (tools/skill_env.py)
        self.browser_whole = False  # `browser_whole_answers` (tools/browser.py)
        self.openclaw = False  # whether a run can be handed to OpenClaw (tools/hand_over.py)
        self.fetch = {}  # the limits of web_fetch the owner set: maxRedirects, maxResponseBytes, timeoutSeconds
        self.rules, self.closed, self.unmapped = [], set(), {}  # unmapped: {setting: the tools it is about, None for all}

    def off(self, name):
        if name in OWN:
            return name == hand_over.NAME and not self.openclaw
        there = OURS.get(name, name)
        return self.off_there(name) or any(tools is None or there in tools for tools in self.unmapped.values())

    def off_there(self, name):
        """Switched off by the owner, so a run in OpenClaw has none either; not one that is only held back here for a setting we don't follow."""
        there = OURS.get(name, name)
        return there in self.closed or any(not rule(there) for rule in self.rules)

    def held(self, name):
        """Only held back here, not switched off by the owner: OpenClaw has it."""
        return self.off(name) and not self.off_there(name)

    def why(self, name):
        """The settings that hold it back here, by their name."""
        return sorted(setting for setting, tools in self.unmapped.items() if tools is None or name in tools)

    def keeps(self, names):
        there = {OURS.get(n, n) for n in names if n not in OWN}
        if hand_over.NAME in names:  # held back here: the first call to it hands the run over, or says that it is off (tools/hand_over.py instead)
            there.discard('browser')
        kept = {setting for setting, tools in self.unmapped.items() if tools is None or there & set(tools)}
        if not kept and 'assistant_signals' in there and self.off('assistant_signals'):
            kept = {'assistant_signals is off'}  # no run of ours works without it
        return sorted(kept)


def records(config):
    """Admin where it is on and mail comes in, and the chats with an AI whose chats are taken in."""
    if not feature_flags.on(config, feature_flags.ALL_DATA):
        return ()
    admin = feature_flags.on(config, 'admin') and any(a.get('service') in MAIL_SERVICES for a in config.get('accounts') or ())
    return tuple(look for look, there in ((own_records.PURCHASES, admin), (own_records.AI_CHATS, coding_chats.account_ids(config))) if there)


def of(config, way=None, skills=True):
    """This Machine's, for a run on that model (route.Route; only web_search depends on it). skills: whether the run is offered any; a list of them we can't follow keeps no other run there. Without an openclaw.json nothing was switched off; one that can't be read keeps every run there."""
    out = Settings()
    out.openclaw = not (config or {}).get('openclaw_off') and bool(shutil.which(str((config or {}).get('openclaw') or 'openclaw')))
    out.browser_whole = feature_flags.on(config, 'browser_whole_answers')
    state = openclaw_gateway.state_dir(config)
    out.notes = any(a.get('service') in notes.SERVICES for a in (config or {}).get('accounts') or ())
    out.records = records(config or {})
    out.lookups = [(a['service'], str(a['id'])) for a in live_lookup.accounts(config)] + [(google_lookup.SERVICE, str(a['id'])) for a in google_lookup.accounts(config)] \
        + [(name, str(a['id'])) for name, services in ((lookups.CALENDAR, CALENDAR_SERVICES), (lookups.MAIL, MAIL_SERVICES)) for a in live_lookup.readable(config, services)]
    try:
        found = json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8'))
    except FileNotFoundError:  # one that had rules for tools before the AI was taken over from there (own_move.lost): not the same as none
        found = None if (config or {}).get(openclaw_off.AI) and route.settings(config).get('tool_rules') is True else {}
    except (OSError, ValueError):
        found = None
    try:
        _read(out, found, config)
        if not feature_flags.on(config, BROWSER):
            out.unmapped[NO_BROWSER] = ('browser',)
        cant = '' if out.off('browser') else browser_owner.never(config, found)
        if cant:  # who has control of the browser
            out.unmapped[cant] = ('browser',)
        if not memory.reach(config)[0]:  # both, as there
            out.closed.update(MEMORY)
        out.search = search.by(config, found, {**os.environ, **route.environment(config, found)}, way) if isinstance(found, dict) else ''
        if skills:
            offered = skill_list.of(config, found or {}, state)
            out.skills, out.skills_there, out.lends = offered.text, offered.missing, offered.lends
            out.unmapped.update(offered.doubts)
    except (AttributeError, TypeError, ValueError):  # not the shape OpenClaw itself accepts
        out.unmapped['openclaw.json'] = None
    if out.search == 'model' and not way.searches():
        out.unmapped["this provider's own search is not checked here"] = ('web_search',)  # route.CHECKED
    if not out.search:
        out.closed.add('web_search')
    _approvals(out, state / 'state' / 'openclaw.sqlite')
    return out


def limited(config):
    """Whether something there holds a tool, a skill or memory back. Without those files nobody knows that any more (own_move.py)."""
    out = Settings()
    try:
        found = json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8'))
        _read(out, found, config)
        skills_off = any(isinstance(entry, dict) and entry.get('enabled') is False for entry in _part(_part(found, 'skills'), 'entries').values())
        _approvals(out, openclaw_gateway.state_dir(config) / 'state' / 'openclaw.sqlite')
        addresses = _part(found, 'browser').get('ssrfPolicy')  # followed when a page opens (browser_start.refused)
        return bool(out.rules or out.closed or out.unmapped or out.fetch or skills_off or addresses or not memory.reach(config)[0])
    except FileNotFoundError:
        return False
    except (OSError, ValueError, AttributeError, TypeError):  # there, and not to be read
        return True


def _read(out, found, config):
    if not isinstance(found, dict) or '$include' in found:
        out.unmapped['openclaw.json'] = None
        return
    agents = _part(found, 'agents')
    entries = agents.get('entries') or {}
    if agents.get('list'):  # an older shape
        entries = {str(a.get('id')): a for a in agents['list']}
    own, usual = entries.get(AGENT) or {}, _part(agents, 'defaults')
    if any('$include' in part for part in (agents, entries, own, usual)):
        out.unmapped['agents'] = None
    boxed = {**_part(usual, 'sandbox'), **_part(own, 'sandbox')}.get('mode')
    if boxed not in (None, 'off'):
        out.unmapped['sandbox.mode'] = None
    scopes = [('tools', _part(found, 'tools')), (f'agents.entries.{AGENT}.tools', _part(own, 'tools'))]
    for name, scope in scopes:
        _scope(out, name, scope)
    profile = next((scope['profile'] for _, scope in reversed(scopes) if scope.get('profile')), 'full')
    if profile not in PROFILES:
        out.unmapped['tools.profile'] = None
    elif PROFILES[profile] is not None:
        more = [scope['alsoAllow'] for _, scope in scopes if scope.get('alsoAllow')]
        if len(more) > 1:  # which of the two counts is OpenClaw's to say
            out.unmapped['tools.alsoAllow'] = None
        out.rules.append(_one_of([*PROFILES[profile], *(more[0] if more else ())]))
    if 'bundle-mcp' in (_part(found, 'plugins').get('deny') or ()):  # OpenClaw's plugin for them
        out.rules.append(lambda tool: '__' not in tool)
    out.tool_servers = sorted(mcp_settings.known_as(config, name) for name, server in _part(_part(found, 'mcp'), 'servers').items()
                              if isinstance(server, dict) and server.get('enabled') is not False and not live_lookup.needless(config, server, name))
    if _part(found, 'browser').get('enabled') is False:
        out.closed.add('browser')
    for key in browser_start.unfollowed(_part(found, 'browser').get('ssrfPolicy')):
        out.unmapped[f'browser.ssrfPolicy.{key}'] = ('browser',)


def _part(found, key):
    part = found.get(key)
    if part is None:
        return {}
    if not isinstance(part, dict):
        raise TypeError(key)
    return part


def _scope(out, name, scope):
    for key, value in scope.items():
        if key not in FREE and value not in (None, False, {}, []):  # byProvider, toolsBySender, gatewayPolicy and whatever comes later
            out.unmapped[f'{name}.{key}'] = None
    if scope.get('allow'):
        out.rules.append(_one_of(scope['allow']))
    if scope.get('deny'):
        denied = _one_of(scope['deny'])
        out.rules.append(lambda tool: not denied(tool))
    for key, value in _part(scope, 'exec').items():
        if value is not None and key not in FREE_EXEC and value not in OPEN_EXEC.get(key, ()):
            out.unmapped[f'{name}.exec.{key}'] = RUNTIME
    if _part(scope, 'fs').get('workspaceOnly'):
        out.unmapped[f'{name}.fs.workspaceOnly'] = FILES
    web = _part(scope, 'web')
    for tool, part in (('web_fetch', _part(web, 'fetch')), ('web_search', _part(web, 'search'))):
        if part.get('enabled') is False:
            out.closed.add(tool)
    limits = [k for k, v in _part(_part(web, 'search'), 'openaiCodex').items() if k not in ('enabled', 'contextSize', 'userLocation') and v not in (None, [])]
    if limits:  # which sites a search may use, or only what OpenAI has kept
        out.unmapped.update({f'{name}.web.search.openaiCodex limits': ('web_search',)})
    for key, least in (('maxRedirects', 0), ('maxResponseBytes', 1), ('timeoutSeconds', 1)):
        most = _part(web, 'fetch').get(key)
        if isinstance(most, (int, float)) and not isinstance(most, bool) and most >= least:
            out.fetch[key] = int(most)
        elif most is not None:
            out.unmapped[f'{name}.web.fetch.{key}'] = ('web_fetch',)
    for key, value in _part(web, 'fetch').items():
        if key not in FREE_FETCH and value not in (None, False, {}):
            out.unmapped[f'{name}.web.fetch.{key}'] = ('web_fetch',)


def _one_of(entries):
    """Whether a tool is named in a list, as OpenClaw reads one: any case, `*`, groups, and a plugin for its tools."""
    if not isinstance(entries, list) or not all(isinstance(e, str) for e in entries):
        raise TypeError('list')
    names = []
    for entry in (e.strip().lower() for e in entries):
        if entry.startswith('group:') and entry != 'group:plugins':
            names += GROUPS.get(entry, ())
        else:
            names.append(re.compile(fnmatch.translate(SAME.get(entry, entry).replace('[', '[[]').replace('?', '[?]'))))

    def named(tool):
        tool = tool.lower()
        owners = () if tool in BUILT_IN else ('group:plugins', 'bundle-mcp' if '__' in tool else PLUGIN)
        return any(n in (tool, *owners) if isinstance(n, str) else any(n.match(t) for t in (tool, *owners)) for n in names)
    return named


LISTED = {'pattern': str, 'id': str, 'argPattern': str, 'lastUsedAt': (int, float), 'lastUsedCommand': str, 'lastResolvedPath': str}
CHOICES = {'security': ('allowlist', 'full', 'deny'), 'ask': ('always', 'off', 'on-miss'), 'askFallback': ('allowlist', 'full', 'deny'), 'autoAllowSkills': (True, False)}


def _known_approvals(found):
    """Whether OpenClaw itself takes this record of approvals: an older one (`agents.default`, `commandText`) it refuses until its
    Doctor has rewritten it, and then no command runs there (its docs/tools/exec-approvals.md)."""
    def policy(part):
        return isinstance(part, dict) and all(part[key] in told for key, told in CHOICES.items() if key in part)

    def entry(e):
        return (isinstance(e, dict) and 'commandText' not in e and all(isinstance(e[key], kind) for key, kind in LISTED.items() if key in e)
                and bool(str(e.get('pattern') or '').strip() and e.get('id')) and e.get('source', 'allow-always') == 'allow-always')
    agents = found.get('agents', {})
    return (found.get('version') == 1 and policy(found.get('defaults', {})) and isinstance(agents, dict) and 'default' not in agents
            and all(policy(a) and isinstance(a.get('allowlist', []), list) and all(map(entry, a.get('allowlist', []))) for a in agents.values()))


def _approvals(out, path):
    """Commands that need an approval, or are held to a list, on this computer: kept in OpenClaw's own state. An older file with
    them that still has to be moved there, and nothing there yet: OpenClaw starts no command then."""
    moved = path.parent.parent / 'exec-approvals.json'
    waiting = moved.exists() or moved.is_symlink()
    if not path.exists():
        if waiting:
            out.unmapped['exec approvals'] = RUNTIME
        return
    try:
        with contextlib.closing(sqlite3.connect(f'{path.resolve().as_uri()}?mode=ro', uri=True, timeout=1)) as db:
            rows = db.execute('SELECT raw_json FROM exec_approvals_config').fetchall()
        if waiting and not rows:
            out.unmapped['exec approvals'] = RUNTIME
        for row in rows:
            found = json.loads(row[0])
            agents = found.get('agents') or {}
            if not _known_approvals(found):
                out.unmapped['exec approvals'] = RUNTIME
            for part in (found.get('defaults') or {}, agents.get('*') or {}, agents.get(AGENT) or {}):
                if part.get('security', 'full') != 'full' or part.get('ask', 'off') != 'off':
                    out.unmapped['exec approvals'] = RUNTIME
    except sqlite3.OperationalError as problem:
        if waiting or 'no such table' not in str(problem):
            out.unmapped['exec approvals'] = RUNTIME
    except (sqlite3.Error, ValueError, AttributeError, TypeError):
        out.unmapped['exec approvals'] = RUNTIME
