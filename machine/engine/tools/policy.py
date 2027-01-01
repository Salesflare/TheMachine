"""What each kind of run may do: one table (RULES), read by the gate, the tool list and the tests. It decides exactly as
the OpenClaw plugin does (openclaw-plugin/review-recovery.ts, index.ts, outbound-urls.ts), nothing wider and nothing
tighter: tests/test_engine_policy.py runs the same calls through both. Only Find my skills gets less here than there (NARROWER). Guards against mistakes, no sandbox."""
from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass, field

from machine.runs import run_record
from machine import key_files
from machine.engine.tools import addresses, js, openclaw_jobs, shell

SIGNALS = 'assistant_signals'
READ_TOOLS = frozenset((SIGNALS, 'memory_search', 'memory_get', 'read', 'file_fetch', 'dir_list', 'dir_fetch', 'ls'))
WEB = frozenset(('web_search', 'web_fetch'))
WRITE_TOOLS = frozenset(('write', 'edit', 'apply_patch', 'multi_edit'))
GBRAIN = frozenset('gbrain__' + name for name in (
    'search', 'query', 'get_page', 'list_pages', 'get_links', 'get_backlinks', 'get_timeline', 'get_tags', 'whois', 'recall',
    'resolve_slugs', 'get_brain_identity'))
SEARCH_TOOLS = frozenset(('tool_search', 'tool_describe', 'tool_call', 'dispatch_action'))  # the tool they run is checked by its own name
# assistant_signals: every action, and those a to-do's run may use before it read its history
ACTIONS = ('status', 'events', 'begin_analysis', 'analysis_page', 'finish_analysis', 'suggest', 'prepare', 'preparation_blocked',
           'preparation_history', 'remember_fact', 'looks_handled', 'handoff_on_it', 'meeting_notes', 'promise', 'related', 'graph',
           'profile_evidence', 'save_profile', 'skills_found', 'correction_sources', 'fix_source', 'bug_offer', 'mail_attachment',
           'slack_read', 'routine_result', 'read_around', 'filter_messages')
SHOP = 'shop_search'
PAGE_SAVE = 'page_save'  # what a page's run hands over (tools/pages.py)
CONNECTOR = ('code_read', 'code_find', 'code_write', 'code_edit', 'add_texts', 'check', 'connector_result')  # writing a connector, in a copy of the app (tools/connector_files.py)
PAGE_MAKER = ('query', 'find', 'write_down', 'hand_in')  # making a whole page (tools/page_maker.py)
FINDING_RESULT = 'finding_result'  # what a look for a finding hands over (tools/finding_result.py)
PAGE_READS = ('events', 'related', 'read_around', 'filter_messages')
ROUTINES = 'routines'  # list, add and change the owner's routines (machine/app/routine_chat.py): a to-do's run only
FIRST_READS = frozenset(('status', 'events', 'preparation_history', 'correction_sources', SHOP))


@dataclass(frozen=True)
class Rule:
    tools: frozenset | None         # the tools it may call; None: every tool
    refusal: str = ''               # what a refused call reads
    actions: tuple = ACTIONS        # the assistant_signals actions it may use
    gbrain: bool = False            # the owner's GBrain too, while it is on
    looks: bool = False             # web pages, the browser to look, and one gh or git command that only reads
    addresses: str = ''             # an address it didn't read: 'refuse' it here, or 'ask' the service (refused when prepared ahead)
    journal: bool = False           # every call goes to the service first (preparation_tool_intent) and into the to-do's steps
    wait: tuple = ()                # seconds an awaited command gets without a limit of its own: (prepared ahead, asked for)


RULES = {
    'preparation': Rule(None, actions=(*ACTIONS, SHOP, ROUTINES), addresses='ask', journal=True, wait=(120, 600)),
    'review': Rule(READ_TOOLS, 'Signal reviews and profile drafts only read: use assistant_signals, memory lookups or read-only file tools.', gbrain=True),
    'profile': Rule(READ_TOOLS, 'Signal reviews and profile drafts only read: use assistant_signals, memory lookups or read-only file tools.'),
    # The app has read the accounts and has the whole list in the run's message: it only says which of those to pick
    'skills': Rule(frozenset((SIGNALS,)), 'Find my skills only picks from its list: report with assistant_signals skills_found; nothing else.', actions=('skills_found',)),
    'routine': Rule(READ_TOOLS, (
        'A routine reads but never posts, sends or changes anything: web pages and searches, the browser to open, read and scroll (no clicking or '
        'typing), read-only gh or git, assistant_signals status, events, related or graph, memory lookups and read-only file tools, then '
        'routine_result. Put what it would post or send in the result as a draft.'),
        actions=('status', 'events', 'related', 'graph', 'routine_result'), gbrain=True, looks=True, addresses='refuse', wait=(120, 120)),
    # Only here, never in OpenClaw. The owner's messages, notes and meetings, as what is on their page has to be found there again: no files, no web, no commands
    'page': Rule(frozenset((SIGNALS, PAGE_SAVE)), 'The run of a page only reads the owner’s messages, notes and meetings (assistant_signals events, related, read_around or '
                 'filter_messages) and hands over its tables with page_save.', actions=PAGE_READS),
    # A whole page, from queries over a small database that is made for it and gone with it (machine/knowledge/page_query.py): nothing else, not even the owner's messages by themselves
    'pagemaker': Rule(frozenset(PAGE_MAKER), 'This run only makes one page of the owner’s: query, find, write_down, then hand_in.', actions=()),
    # Only here too: the files of one new connector in a copy of the app, and the service's documentation on the web. Nothing of the owner's
    'connector': Rule(frozenset((*CONNECTOR, *WEB)), 'This run only writes a connector: code_read, code_find, code_write, code_edit, add_texts, check, web_search, web_fetch, then connector_result.', actions=()),
    # Only here too: a routine's reading without its browser, commands, files and notes memory: those know no Work or Personal, and this run stays in one
    'finding': Rule(frozenset((SIGNALS, FINDING_RESULT, *WEB)), 'This run only looks: assistant_signals events, related, read_around or filter_messages, web_search and web_fetch, then finding_result.',
                    actions=PAGE_READS, addresses='refuse'),
}
NARROWER = ('skills', 'page', 'pagemaker', 'connector', 'finding')
REPEATS = "This run already has the Machine's own rules; that skill repeats them. Carry on without it."
EDITS = ('Preparations do not edit the running assistant or Gateway. For The Machine, fix a git clone under its fix folder and offer a merge '
         '(PREPARATION.md); otherwise describe the fix in the result.')
CREDENTIALS = 'Preparations do not use credentials or owner approvals.'
COVERS = 'That path includes credential folders. Search a narrower folder (e.g. ~/Documents, ~/Downloads or the workspace).'
JOB_FILES = (" A Claude Code or Codex job's files are readable and runnable in its work folder (agent-jobs/<job>/work), not elsewhere in "
             'its job folder.')


@dataclass
class Decision:
    """refused: why the call doesn't run ('' when it may). marks: what the service is told with it (preparation_tool_intent).
    awaited: a command the run waits for that has no limit of its own."""
    refused: str = ''
    marks: dict = field(default_factory=dict)
    awaited: bool = False


def kind_of(session):
    return next((kind for kind, prefix in run_record.SESSIONS.items() if session.startswith(prefix)), None)


def only_reads(kind):
    """Whether a run of this kind may change nothing at all."""
    rule = RULES.get(kind)
    return rule is not None and rule.tools is not None


def plain_name(name):
    return re.sub('^openclaw_*', '', name)


# --- a routine's look at a page -------------------------------------------------------------------------------------------

_LOOKS = frozenset(('status', 'start', 'profiles', 'tabs', 'open', 'focus', 'close', 'snapshot', 'screenshot', 'navigate', 'console',
                    'requests', 'errors', 'text'))
_LOOK_ACTS = frozenset(('hover', 'scrollIntoView', 'wait', 'resize', 'press'))
_KEYS = js.js(r'^(?:PageDown|PageUp|ArrowDown|ArrowUp|ArrowLeft|ArrowRight|Home|End|Escape|Esc)$')
_WEB = js.js(r'^(?:https?:\/\/|about:blank$)', 'i')


def _one_of(value, names):
    return isinstance(value, str) and value in names


def browser_looks(params):
    act = params.get('action') == 'act'
    if not act and not _one_of(params.get('action'), _LOOKS):
        return False
    if any(js.true(params.get(k)) for k in ('path', 'paths', 'into')) or any(
            params.get(k) is not None and not _WEB.search(js.text(params[k])) for k in ('targetUrl', 'url')):
        return False
    if not act:
        return True
    request = {**params, **(params['request'] if isinstance(params.get('request'), dict) else {})}
    if (not _one_of(request.get('kind'), _LOOK_ACTS) or request.get('text') is not None
            or any(js.true(request.get(k)) for k in ('fn', 'submit', 'fields', 'values'))):
        return False
    return request['kind'] != 'press' or bool(_KEYS.search(js.text(request['key']) if js.true(request.get('key')) else ''))


# --- folders ------------------------------------------------------------------------------------------------------------

_PATCHED = re.compile('^\\*\\*\\* (?:Add File|Update File|Delete File|Move to): ([^\n\r\u2028\u2029]+)', re.M)
_READERS = js.js(r'(?:^|[\s|;&(])(?:rg|grep|egrep|ag|ack|cat|tar|zip|cp|rsync|scp)\s')
_OWNER_SERVICE = js.js(r'owner-token|X-Assistant-Owner|confirm_action', 'i')
_GOG_AUTH, _SPLIT, _PATH = js.js(r'\bgog\s+auth\b'), js.js(r'''[\s|;&()'"=]+'''), js.js(r'^[\/~.]')
_CLAIM_WAIT = js.js(r'\bclaim\b[^\n;|&]*\s--wait[ =](\d{1,3})\b')
_SKILL = js.js(r'^[a-z0-9][a-z0-9_-]{0,100}$', 'i')


def _dirname(path):
    return os.path.dirname(path.rstrip('/')) or ('/' if path.startswith('/') else '.')


def _within(path, folder):
    return path == folder or path.startswith(folder + '/')


def _real(path):
    """Where a path really is: links followed up to the last part that exists."""
    at, rest = path, ''
    while True:
        try:
            return shell.resolved(os.path.realpath(at, strict=True), rest or '.', '')
        except OSError:
            up = _dirname(at)
            if up == at:
                return path
            name = at[len(up):].lstrip('/')
            at, rest = up, name + ('/' + rest if rest else '')


def path_params(params):
    return [params[k] for k in ('path', 'file_path', 'filePath', 'file', 'dir', 'directory', 'target') if isinstance(params.get(k), str)]


def _patch_paths(params):
    text = next((params[k] for k in ('patch', 'input', 'command', 'content') if isinstance(params.get(k), str) and '*** ' in params[k]), '')
    return [found.strip(js.STRIPPED) for found in _PATCHED.findall(text)]


class Policy:
    """The rules on this Machine. `config`: The Machine's own, None when it can't be read. `skills`: OpenClaw's folder of
    skills it wrote itself. `web_search`: whether a search provider is set up, for what a refused address says."""

    def __init__(self, home, workspace, config_path, config, skills='', web_search=lambda: False):
        self.home, self.workspace, self.skills, self.web_search = home, workspace, skills, web_search
        given, config = config, config or {}
        self.config = config
        data = home + '/.local/share/personal-assistant'
        kept = [os.path.dirname(config_path), *(_dirname(js.text(v)) for v in (config.get('credentials') or {}).values())] if given is not None else []
        self.secrets = [data, *(home + p for p in ('/.openclaw/secrets', '/.openclaw/credentials', '/.config/gogcli', '/.ssh', '/.gnupg')), *kept]
        self.app = self.at(str(config.get('app_dir') or workspace + '/tools/personal-assistant'))
        self.protected = [self.app, *(home + p for p in ('/.openclaw/openclaw.json', '/.openclaw/extensions', '/.config/systemd'))]
        self.jobs = _dirname(self.at(str(config.get('database') or data + '/events.sqlite'))) + '/agent-jobs'
        self.job_work = re.compile(re.escape(self.jobs) + r'/aj_[0-9a-f]{16}/work(?=/|\Z)')
        self.job_work_named = re.compile(re.escape(self.jobs) + f'/aj_[0-9a-f]{{16}}/work(?:/[^{js.SPACES}\'"`;&|<>()]*)?')
        self.domains = addresses.owner_domains(config)
        gbrain = config.get('gbrain')
        self.gbrain = isinstance(gbrain, dict) and gbrain.get('on') is True and js.true(gbrain.get('consent_at'))

    def at(self, path):
        return shell.resolved(self.workspace, path, self.home)

    def job_path(self, path):
        """A Claude Code or Codex job's own work folder: inside the data folder, but its files are no credentials."""
        full = self.at(path)
        job = self.job_work.match(full)
        return bool(job) and _within(_real(full), _real(job[0]))

    def secret(self, path):
        return any(_within(self.at(path), d) for d in self.secrets) and not self.job_path(path)

    def _credentials(self, verb, paths):
        named = any(self.secret(p) and self.at(p).startswith(self.jobs + '/') for p in paths)
        return f'Preparations do not {verb} credentials.' + (JOB_FILES if named else '')

    def _covers_secret(self, word, folder):
        path = shell.resolved(folder, word, self.home)
        if self.job_path(path):
            return False
        return any(_within(path, d) or d.startswith('/' if path == '/' else path + '/') for d in self.secrets)

    def _changes(self, tool, params):
        """Why a to-do's run may not do this step; '' when it may. Loose on purpose: what the owner asks, runs."""
        paths = path_params(params)
        if any(map(self.secret, paths)):
            return self._credentials('read', paths)
        if tool in WRITE_TOOLS:
            paths += _patch_paths(params)
            if any(map(self.secret, paths)):
                return self._credentials('touch', paths)
            return EDITS if any(_within(self.at(p), d) for p in paths for d in self.protected) else ''
        if openclaw_jobs.adds(tool, params):
            return openclaw_jobs.REFUSED
        if tool not in shell.TOOLS:
            return ''
        text = shell.command(params)
        folder = self.at(js.text(next((params[k] for k in ('cwd', 'workdir') if js.true(params.get(k))), self.workspace)))
        outside = self.job_work_named.sub(lambda m: '' if self.job_path(m[0]) else m[0], text)
        if _OWNER_SERVICE.search(text) or any(d in outside for d in self.secrets) or _GOG_AUTH.search(text):
            return CREDENTIALS
        if any(_within(shell.resolved(folder, p, self.home), d) for stage in shell.stages(text) for p in shell.written(stage) for d in self.protected):
            return EDITS
        if _READERS.search(text) and any(_PATH.search(w) and self._covers_secret(w, folder) for w in _SPLIT.split(text)):
            return COVERS
        return ''

    def _repeats_rules(self, tool, params):
        if not self.skills:
            return False
        name = ''
        if tool == 'skills_read':
            name = js.text(params['name']).strip(js.STRIPPED) if js.true(params.get('name')) else ''
        else:
            file = next((p for p in map(self.at, path_params(params)) if p.startswith(self.skills + '/') and p.endswith('/SKILL.md')), '')
            name = file[len(self.skills) + 1:-len('/SKILL.md')]
        if not _SKILL.search(name):
            return False
        try:
            with open(f'{self.skills}/{name}/SKILL.md', encoding='utf-8', errors='replace') as f:
                return SIGNALS in f.read()
        except OSError:
            return False

    def tools(self, kind):
        """The tools a kind may call; None: every tool."""
        rule = RULES[kind]
        if rule.tools is None:
            return None
        return rule.tools | (GBRAIN if rule.gbrain and self.gbrain else frozenset()) | (WEB | {'browser'} | shell.TOOLS if rule.looks else frozenset())

    def _may(self, rule, tool, params):
        if tool in rule.tools or (rule.gbrain and self.gbrain and tool in GBRAIN):
            return True
        return rule.looks and (tool in WEB or tool == 'browser' and browser_looks(params) or tool in shell.TOOLS and shell.reads_only(params))

    def decide(self, kind, tool, params, seen):
        """Whether a run of this kind may make this call now. seen: the addresses it read (addresses.Seen)."""
        rule, tool, params = RULES[kind], plain_name(tool), params if isinstance(params, dict) else {}
        # `block_key_files`: before anything else, in every kind; a tool inside tool_call comes by here itself
        key_file = '' if tool in SEARCH_TOOLS else key_files.refused(tool, params, self.workspace, self.config)
        if key_file:
            return Decision(key_file)
        if self._repeats_rules(tool, params):
            return Decision(REPEATS)
        if tool in SEARCH_TOOLS and rule.tools is not None:
            return Decision()
        if rule.tools is not None and (
                not self._may(rule, tool, params) or any(map(self.secret, path_params(params)))
                or tool == SIGNALS and rule.actions != ACTIONS and not _one_of(params.get('action'), rule.actions)):
            return Decision(rule.refusal)
        refused = '' if rule.tools is not None else self._changes(tool, params)
        if refused or tool in SEARCH_TOOLS:
            return Decision(refused)
        unread = bool(rule.addresses) and addresses.unread(seen, tool, params, self.domains)
        if unread and rule.addresses == 'refuse':
            return Decision(addresses.blocked(self.web_search()))
        marks = {}
        if rule.journal:
            marks = {'read_only': first_read(tool, params)}
            if shell.sends(tool, params):
                marks['sends'] = True
            if unread:
                marks.update(unread_address=True, web_search=bool(self.web_search()))
        awaited = (bool(rule.wait) and tool in shell.TOOLS and params.get('awaitResults') is True
                   and params.get('timeoutSeconds') is None and params.get('timeout') is None)
        if awaited and rule.journal:
            marks['awaited'] = True
        return Decision(marks=marks, awaited=awaited)


def first_read(tool, params):
    """A step a to-do's run may take before it read what earlier runs did."""
    return tool in WEB or tool in READ_TOOLS and (tool != SIGNALS or _one_of(params.get('action'), FIRST_READS))


def command_seconds(kind, params, ahead):
    """The limit of an awaited command that names none; `claim --wait 10` keeps its minutes on top."""
    waits = _CLAIM_WAIT.search(shell.command(params))
    return RULES[kind].wait[0 if ahead else 1] + (int(waits[1]) * 60 if waits else 0)


def load(config_path='', config=None, home='', environ=os.environ, web_search=lambda: False):
    """The policy of this Machine, from the same places the plugin reads; `config` when the app has it open already."""
    home = home or os.path.expanduser('~')
    path = str(config_path or environ.get('ASSISTANT_CONFIG') or home + '/.local/share/personal-assistant/config.json')
    if config is None:
        try:
            with open(path, encoding='utf-8') as f:
                config = json.load(f)
        except (OSError, ValueError):
            config = None
    state = shell.resolved('/', environ.get('OPENCLAW_STATE_DIR') or home + '/.openclaw', home)
    config = config if isinstance(config, dict) else None
    workspace = shell.resolved('/', str((config or {}).get('openclaw_workspace') or environ.get('OPENCLAW_WORKSPACE') or home + '/.openclaw/workspace'), home)
    return Policy(home, workspace, path, config,
                  state + '/agents/main/agent/workshop-skills', web_search)
