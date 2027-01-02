"""Guards for the code layout (docs/code-map.md): what keeps code moving between modules safe while assistant.py is
split up. Static checks of the source only; nothing is imported or run.

- every module defines or imports each global name it uses, so a function moved without its import fails here and
  not with a NameError at runtime;
- no module loads assistant.py except the entry points that do so today (tests may);
- each table is created by one module, its owner, and written only by its owner, apart from the writers listed in
  OTHER_WRITERS as they are today;
- modules in machine/ import only from their own layer or the ones below it (each area's LAYER), never `*`;
- to-do statuses are named from machine/todo_states.py, never spelled out as a list in code or SQL;
- only timeutil.py reads the real clock (datetime.now, date.today), so tests can pin it;
- config.json is read through google_api.upgrade, so every account has its service named (RAW_CONFIG_READERS aside);
- Python files stay under PY_LINE_BUDGET lines and PY_BYTE_BUDGET bytes, apart from today's bigger ones in
  PY_OVER_BUDGET, whose ceilings only come down;
- i18n_extract's dashboard AREAS all resolve;
- every one-shot model turn goes through model_service.run, none starts `openclaw infer model` itself.
- every `openclaw` command the app starts goes through machine/openclaw_cli.py (one at a time per 4 GB), and no
  function hands plain subprocess.run on to one that takes the gate. The graph children share the same gate.

`python3 tests/test_architecture.py --owners` prints each module with the tables it owns."""
import ast
import builtins
import fnmatch
import functools
import gzip
import json
import pathlib
import re
import symtable
import sys
import unittest

import dashboard_parts
from machine.web import comments
from machine.knowledge import page_query

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {'node_modules', '.git', '.venv', '__pycache__', 'target'}  # target: what Rust builds, and on CI Rust itself (tests/engine_program.py)


def python_files(tests=True):
    """Every Python file in the repository (relative path, posix), subfolders included, so code moved into a folder
    stays covered."""
    out = []
    for path in sorted(ROOT.rglob('*.py')):
        parts = path.relative_to(ROOT).parts
        if SKIP_DIRS & set(parts[:-1]) or (not tests and parts[0] == 'tests'):
            continue
        out.append(path.relative_to(ROOT).as_posix())
    return out


@functools.lru_cache(maxsize=4)
def nodes(name):
    """Every node of a file's syntax tree. Kept for a few files only: the trees of them all take a gigabyte. What several guards ask
    of every file is in answers()."""
    return list(ast.walk(ast.parse((ROOT / name).read_text(encoding='utf-8'), name)))


@functools.lru_cache(maxsize=None)
def answers(name):
    """What the guards ask of every file outside tests/, from one walk of its tree, which is let go after."""
    found = nodes.__wrapped__(name)
    return {'strings': tuple(sql_strings(found)), 'loads assistant': loads_module(found, lambda m: m == 'assistant'),
            'loads parts': loads_module(found, lambda m: m in APP_PARTS or ('.' not in m and m.endswith('_app'))),
            'raw config': raw_config_reads(found), 'clock': clock_reads(found)}


# --- names -----------------------------------------------------------------------------------------------------------

# names a module has without defining them
MODULE_NAMES = set(dir(builtins)) | {'__file__', '__name__', '__doc__', '__spec__', '__loader__', '__package__',
                                     '__builtins__', '__path__', '__annotations__', '__dict__', '__cached__'}
# names the compiler adds to scopes in some Python versions (class cells, annotation scopes)
COMPILER_NAMES = {'__class__', '__classcell__', '__classdict__', '__conditional_annotations__', '__annotate__'}


def undefined_names(source, filename='<module>'):
    """[(name, line)] of global names the module uses (at its top level or in any function, class, lambda or
    comprehension) that it never defines, imports or assigns (`global x; x = ...` counts)."""
    top = symtable.symtable(source, filename, 'exec')
    defined, used = set(), set()
    for symbol in top.get_symbols():
        if symbol.is_assigned() or symbol.is_imported() or symbol.is_namespace():
            defined.add(symbol.get_name())
        elif symbol.is_referenced():
            used.add(symbol.get_name())

    def walk(table):
        for child in table.get_children():
            for symbol in child.get_symbols():
                if not symbol.is_global():
                    continue
                if symbol.is_declared_global() and symbol.is_assigned():
                    defined.add(symbol.get_name())
                if symbol.is_referenced():
                    used.add(symbol.get_name())
            walk(child)
    walk(top)
    if '*' in defined:  # `from x import *`: can't tell
        return []
    missing = {n for n in used - defined - MODULE_NAMES - COMPILER_NAMES if not n.startswith('.')}
    if not missing:
        return []
    lines = {}
    for node in ast.walk(ast.parse(source, filename)):
        if isinstance(node, ast.Name) and node.id in missing:
            lines[node.id] = min(lines.get(node.id, node.lineno), node.lineno)
    return sorted((name, lines.get(name, 0)) for name in missing)


# --- assistant.py ----------------------------------------------------------------------------------------------------

# Modules that load assistant.py today. assistant.py is the composition root: the service runs it as `__main__`, so an
# `import assistant` elsewhere makes a second copy with its own Store, SourceError and globals. Move what a module
# needs out of assistant.py instead of adding a module here. Tests may load it.
LOADS_ASSISTANT = {
    'cli.py': 'the command line, an entry point (spec_from_file_location)',
    'sandbox/load.py': 'the sandbox, an entry point',
    'sandbox/run.py': 'the sandbox, an entry point',
}
LOADERS = {'spec_from_file_location', 'import_module', '__import__', 'load_source', 'run_path'}

# assistant.py is frozen: the entry (`main()`) and the names it hands out to the code and tests that still read them
# through it. No new code goes in (a def, a class or an assignment beyond ASSISTANT_OWN), and the names it binds may only
# go down: ASSISTANT_NAMES is today's count, a new import fails, and one taken out fails until the count comes down to
# match. Import a name from its own module instead (tests too).
ASSISTANT_NAMES = 1029
ASSISTANT_OWN = {'main'}


def assistant_bindings():
    """({name assistant.py binds at the top}, {names it defines itself: def, class or assignment})."""
    tree = ast.parse((ROOT / 'assistant.py').read_text(encoding='utf-8'))
    bound, own = set(), set()
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            bound |= {(alias.asname or alias.name).split('.')[0] for alias in node.names if alias.name != '*'}
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            own.add(node.name)
        elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            own |= {n.id for target in targets for n in ast.walk(target) if isinstance(n, ast.Name)}
    return bound | own, own


# App's parts that were <domain>_app.py at the root and moved into machine/app/
APP_PARTS = {f'machine.app.{name}' for name in (
    'agents', 'ai_access', 'birthdays', 'birthdays_facebook', 'bring_in', 'calendar', 'connect_dots',
    'corrections', 'discoveries', 'gbrain', 'goals', 'history_notes', 'learned_skills', 'meet',
    'memory_import', 'missed_work', 'note_pages', 'reading_digest', 'recurring', 'reorder', 'routines',
    'secondhand', 'skills', 'stay_in_touch', 'subscriptions', 'support',
    'whatsapp_images')}
STAND_IN = re.compile(r"^sys\.modules\[__name__\] = importlib\.import_module\('machine\.", re.M)


def loads_module(found, wanted):
    """Lines where the module imports a module for which wanted(name) is true: import, from-import, or a loader call
    (importlib, runpy) naming it or its file."""
    lines = []
    for node in found:
        names = []
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and not node.level:
            names = [node.module or '', *(f'{node.module}.{alias.name}' for alias in node.names)]
        elif isinstance(node, ast.Call):
            func = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, 'id', '')
            if func in LOADERS:
                names = [c.value.removesuffix('.py') for c in ast.walk(node)
                         if isinstance(c, ast.Constant) and isinstance(c.value, str)]
        if any(wanted(name) for name in names):
            lines.append(node.lineno)
    return lines


# --- machine/ layers -------------------------------------------------------------------------------------------------

# The package assistant.py's code moves into (docs/code-map.md). Each top-level module or folder of machine/ has a layer;
# a module imports only from its own layer or the ones below it (and any root module), so the code can't grow a cycle
# and Store and App's helpers stay importable without them. An area declares its layer itself, `LAYER = n` at the top
# of its module (machine/<area>.py) or package (machine/<area>/__init__.py), with what it is in a comment; a new area
# declares it in the pull request that adds it. Lazy imports inside a function count too.
# `python3 tests/test_architecture.py --layers` prints them, lowest first.


def declared_layer(path):
    """The LAYER an area's module or package __init__ declares (an int literal), or None."""
    for node in ast.parse(path.read_text(encoding='utf-8'), str(path)).body:
        if (isinstance(node, ast.Assign) and [getattr(t, 'id', None) for t in node.targets] == ['LAYER']
                and isinstance(node.value, ast.Constant) and type(node.value.value) is int):
            return node.value.value
    return None


def machine_layers():
    """{area: layer} for every top-level module and package of machine/ that declares one."""
    found = {}
    for path in sorted((ROOT / 'machine').iterdir()):
        if path.suffix == '.py' and path.stem != '__init__':
            area, source = path.stem, path
        elif path.is_dir() and (path / '__init__.py').exists():
            area, source = path.name, path / '__init__.py'
        else:
            continue
        layer = declared_layer(source)
        if layer is not None:
            found[area] = layer
    return found


MACHINE_LAYERS = machine_layers()


def machine_area(module):
    """'store' for machine.store.cards, None for a module outside machine/ (or machine itself)."""
    parts = module.split('.')
    return parts[1] if len(parts) > 1 and parts[0] == 'machine' else None


def machine_layer_problems(rel, source):
    """[(line, problem)] of a machine/ module's imports that break the layer rule, or of `import *`."""
    parts = rel.removesuffix('.py').split('/')
    package = parts[:-1]  # what a relative import starts from (an __init__'s own package)
    if parts[-1] == '__init__':
        parts = parts[:-1]
    own = machine_area('.'.join(parts))
    problems = []
    if own is None:  # machine/__init__.py stays empty, so importing one area never loads another
        return [(n.lineno, 'machine/__init__.py imports nothing') for n in ast.walk(ast.parse(source, rel))
                if isinstance(n, (ast.Import, ast.ImportFrom))]
    if own not in MACHINE_LAYERS:
        return [(1, f'machine/{own} has no layer: declare LAYER = <n> at the top of it (tests/test_architecture.py, machine/ layers)')]
    for node in ast.walk(ast.parse(source, rel)):
        wanted = []
        if isinstance(node, ast.Import):
            wanted = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if any(alias.name == '*' for alias in node.names):
                problems.append((node.lineno, 'no `import *` in machine/: name what it uses'))
            if node.level:
                if node.level > len(package):
                    problems.append((node.lineno, 'a relative import above machine/'))
                    continue
                base = package[:len(package) - node.level + 1]
                module = '.'.join(base + ([node.module] if node.module else []))
            else:
                module = node.module or ''
            # `from machine import store` and `from . import store` name the area in the imported names
            wanted = [f'{module}.{alias.name}' for alias in node.names] if machine_area(module) is None else [module]
        for name in wanted:
            area = machine_area(name)
            if area is None or area == own:
                continue
            if area not in MACHINE_LAYERS:
                problems.append((node.lineno, f'imports machine.{area}, which declares no LAYER'))
            elif MACHINE_LAYERS[area] > MACHINE_LAYERS[own]:
                problems.append((node.lineno, f'machine.{own} (layer {MACHINE_LAYERS[own]}) imports machine.{area} '
                                              f'(layer {MACHINE_LAYERS[area]}): move what it needs down a layer, or '
                                              'pass it in'))
    return sorted(problems)


# --- to-do statuses --------------------------------------------------------------------------------------------------

# machine/todo_states.py declares every to-do status and the groups the code asks about. Two or more of them spelled
# out somewhere else, as a tuple, list or set, or as an SQL IN list in a string, is a second definition that can drift
# from the first: name a group from todo_states there (a new one, with its reason, when a module means something else).
TODO_STATES_FILE = 'machine/todo_states.py'
TODO_STATUSES = {'pending', 'accepted', 'prepared', 'instructions', 'snoozed', 'completed', 'rejected'}
SQL_WORD_LIST = re.compile(r"\(\s*'[a-z_]+'(?:\s*,\s*'[a-z_]+')+\s*\)")


def todo_status_literals(source, filename='<module>'):
    """[(line, literal)] of to-do status lists spelled out in a module's code or its SQL strings."""
    found = []
    for node in ast.walk(ast.parse(source, filename)):
        if isinstance(node, (ast.Tuple, ast.List, ast.Set)) and len(node.elts) >= 2 and all(
                isinstance(e, ast.Constant) and isinstance(e.value, str) and e.value in TODO_STATUSES for e in node.elts):
            found.append((node.lineno, ast.unparse(node)))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            for match in SQL_WORD_LIST.finditer(node.value):
                if set(re.findall(r"'([a-z_]+)'", match.group(0))) <= TODO_STATUSES:
                    found.append((node.lineno, match.group(0)))
    return sorted(found)


# The page's scripts read the same groups from the page's JSON (dashboard_parts.kinds_json: TODO.CLOSED, ...): a list
# of two or more statuses in a script is the same second definition.
JS_STATUS_LIST = re.compile(r"""\[\s*(["'`])([a-z_]+)\1(?:\s*,\s*(["'`])[a-z_]+\3)+\s*\]""")


def js_todo_status_lists(source):
    """[(line, list)] of to-do status lists spelled out in a page script."""
    return [(source.count('\n', 0, m.start()) + 1, m.group(0)) for m in JS_STATUS_LIST.finditer(source)
            if set(re.findall(r"""["'`]([a-z_]+)["'`]""", m.group(0))) <= TODO_STATUSES]


# --- the dashboard's address -----------------------------------------------------------------------------------------

# machine/dashboard_link.py builds every link to the dashboard from dashboard_host and dashboard_path; a line elsewhere
# that puts https:// and one of them together builds one by hand. browser.py's viewer link puts the dashboard's path
# inside the viewer's own (browser_viewer.view_link).
HAND_BUILT_LINK = re.compile(r'https://.*dashboard_(host|path)|dashboard_(host|path).*https://')
LINK_BUILDERS = {'machine/dashboard_link.py', 'machine/browser.py'}

# --- languages -------------------------------------------------------------------------------------------------------

# locale_prefs.LANGUAGE_TABLE names every language the app speaks; a table of language names elsewhere is a second one.
LANGUAGE_FILE = 'machine/locale_prefs.py'
SPELLED_LANGUAGE = re.compile(r"""['"](?:nl|de|fr|es|it|ja|ko|ru|pt(?:-BR)?|zh(?:-CN)?)['"]\s*:\s*['"](?:Dutch|German|French|Spanish"""
                              r"""|Italian|Japanese|Korean|Russian|Portuguese|Chinese|Nederlands|Deutsch|Français|Español|Italiano"""
                              r"""|Português)\b[^'"]*['"]""")


# --- the clock -------------------------------------------------------------------------------------------------------

# timeutil.clock() is the one place the app reads the current time, so a test can pin it (tests/pinned.py). Anywhere
# else, datetime.now(), datetime.utcnow(), datetime.today() and date.today() read the real clock past the pin: use
# timeutil.clock() (aware, UTC by default; clock(None) is naive local time) and timeutil.today(). Tests, scripts/ and
# sandbox/ (tools run beside the app; the sandbox can drive an older installed app) may read it.
CLOCK_FILE = 'timeutil.py'
CLOCK_FREE_DIRS = ('tests/', 'scripts/', 'sandbox/')
# Modules `import installer` loads: they import timeutil inside a function, since timeutil reads the time zone when it
# loads and the installer imports them before it checks the time zone. The list may only shrink.
LOCAL_TIMEUTIL = frozenset({'evals/pages/run.py',  # that of the app it measures (--app)
                            'machine/sources/caldav_calendar.py', 'machine/grant_history.py', 'machine/sources/imap_mail.py', 'installer.py', 'machine/bridge_wait.py', 'machine/sources/mail_grants.py', 'machine/message_seal.py',
                            'machine/sources/ms_graph.py', 'onboarding.py', 'machine/setup/signal_setup.py'})


def clock_reads(tree_nodes):
    """Lines that read the real clock directly: datetime.now / utcnow / today and date.today, called or passed on."""
    found = []
    for node in tree_nodes:
        if isinstance(node, ast.Attribute) and node.attr in ('now', 'utcnow', 'today'):
            owner = node.value.attr if isinstance(node.value, ast.Attribute) else getattr(node.value, 'id', None)
            if owner == 'datetime' or (owner == 'date' and node.attr == 'today'):
                found.append(node.lineno)
    return sorted(found)


# --- config.json's accounts ------------------------------------------------------------------------------------------

# An account from before connections named their service has no `service` key; it has always meant Gmail (or its
# transport's service, names.account_service). google_api.upgrade names it once, on every load of config.json the
# service and setup take (onboarding.load, App's start, follow_config), so every reader of `service` sees it. A module
# reading config.json itself must go through one of those (or read one other key straight off it): a raw read hands
# its readers an account they silently skip (a Gmail missing from a weekly template, twice). Today's raw readers
# (install, backup, moving, support: they copy or rewrite the file) stay; the list may only shrink.
CONFIG_FILE_READ = re.compile(r'config_path|\.config\b|config\.json')
RAW_CONFIG_READERS = frozenset({'assistant.py', 'machine/backup/core.py', 'machine/backup/review.py', 'installer.py', 'machine/app/backup_settings.py',
                                'machine/export/moving.py', 'retention.py', 'machine/setup/steps.py', 'machine/setup/support.py'})


def raw_config_reads(tree_nodes):
    """Lines that json.loads config.json's text and keep the whole of it (or its accounts) without google_api.upgrade."""
    parents = {child: node for node in tree_nodes for child in ast.iter_child_nodes(node)}
    found = []
    for node in tree_nodes:
        if not (isinstance(node, ast.Call) and ast.unparse(node.func) == 'json.loads' and len(node.args) == 1):
            continue
        text = node.args[0]
        if not (isinstance(text, ast.Call) and isinstance(text.func, ast.Attribute) and text.func.attr == 'read_text'):
            continue
        source = ast.unparse(text.func.value)
        if not CONFIG_FILE_READ.search(source) or 'example' in source:
            continue
        up = parents.get(node)
        if isinstance(up, ast.Call) and ast.unparse(up.func) in ('google_api.upgrade', 'upgrade'):
            continue
        key = (up.slice if isinstance(up, ast.Subscript) else parents[up].args[0] if isinstance(up, ast.Attribute) and up.attr == 'get'
               and isinstance(parents.get(up), ast.Call) and parents[up].args else None)
        if isinstance(key, ast.Constant) and key.value != 'accounts':
            continue  # one other setting read straight off the file
        found.append(node.lineno)
    return found


# --- tables ----------------------------------------------------------------------------------------------------------

CREATE = re.compile(r'\bCREATE\s+(?:(?:VIRTUAL\s+)?TABLE|VIEW)\s+(?:IF\s+NOT\s+EXISTS\s+)?["`\[]?([A-Za-z_]\w*)\b(?!\.)')
WRITE = re.compile(r'\b(?:INSERT(?:\s+OR\s+[A-Z]+)?\s+INTO|REPLACE\s+INTO|DELETE\s+FROM)\s+["`\[]?([A-Za-z_]\w*)\b(?!\.)'
                   r'|\bUPDATE(?:\s+OR\s+[A-Z]+)?\s+["`\[]?([A-Za-z_]\w*)["`\]]?\s+SET\b')

SQL_WORD = re.compile('CREATE|INSERT|REPLACE|UPDATE|DELETE')

# Tables more than one module creates today: the owner. The others' CREATE stays allowed until the code moves.
SHARED_SCHEMA = {
    'contact_photo_links': ('machine/sources/enrichment.py', {'machine/graph/core.py'}),
    'enrich_prefs': ('machine/sources/enrichment.py', {'machine/graph/core.py', 'machine/security_levels.py'}),
    'event_search': ('machine/message_seal.py', {'assistant.py'}),
    'person_facts': ('machine/sources/enrichment.py', {'machine/graph/core.py'}),
    'person_photo_tries': ('machine/sources/enrichment.py', {'machine/graph/core.py'}),
    'team_learning_prefs': ('machine/learning/team_learnings.py', {'machine/security_levels.py'}),
}

# Modules that write a table another module owns, as of 2026-10-29. Each is a place where a move can break an
# invariant the owner keeps (sealing, cards' state, counts), so the list may only shrink: write through a function of
# the owner instead. One table per line, sorted, so parallel pull requests merge.
OTHER_WRITERS = {
    'action_jobs': {'machine/people/follow_ups.py', 'machine/app/action_runs.py', 'machine/app/preparation.py',
                    'machine/export/hold.py', 'sandbox/load.py',  # sandbox: the demo's sends made in one click
                    'evals/ask-for-ais/open_with.py'},  # the eval's made-up Machine: a reply that really went out
    # one feature in two steps: papers.py reads a mail into papers, rows.py works the purchases and contracts out of them
    **{f'admin_{t}': {'machine/admin/rows.py'} for t in ('buys', 'contracts', 'said', 'state', 'uses')},
    'admin_contracts': {'machine/admin/rows.py', 'evals/proactive/look-further/unused.py'},  # the eval's made-up services, their invoices and its browser
    'admin_papers': {'evals/proactive/look-further/unused.py'},
    'admin_queue': {'machine/admin/sieve.py'},  # which mail waits, and the first question's yes or no
    'agent_jobs': {'machine/agents/remote.py', 'assistant.py', 'sandbox/load.py'},
    'agent_result_receipts': {'machine/agents/remote.py'},
    'analyses': {'machine/graph/core.py', 'machine/app/review.py', 'sandbox/load.py', 'machine/work_removal.py'},
    'board_backfill_asks': {'machine/graph/board_reviews.py'},  # a review's board checks, moved out of machine/graph/core.py (its line budget)
    'board_backfills': {'machine/graph/board_reviews.py', 'sandbox/load.py'},
    'board_fit_undo': {'machine/graph/board_reviews.py'},
    'board_fits': {'machine/graph/board_reviews.py'},
    'board_offers': {'assistant.py'},
    'browser_devices': {'evals/own-records/run.py', 'evals/proactive/look-further/unused.py', 'evals/proactive/searches/run.py'},  # the eval's made-up browser, whose owner said yes to preparing with it
    'boards': {'machine/shared_graph/core.py', 'evals/marketplace-skills/run.py'},  # the eval's made-up Machine: a board for its projects
    'calendar_writes': {'machine/app/meeting_writes.py'},
    'chats': {'telegram_mirror.py'},
    'checkpoints': {'machine/app/sync.py', 'sandbox/load.py'},
    'crm_fields': {'evals/marketplace-skills/run.py'},  # the eval's made-up Machine: its own CRM fields
    'crm_tags': {'machine/people/crm_import.py', 'evals/marketplace-skills/run.py', 'evals/graph-filters/run.py'},  # the evals' made-up Machine: tags as a build leaves them
    'decisions': {'machine/graph/core.py', 'machine/work_removal.py', 'evals/dismissals/run.py'},  # the eval: what its made-up owner decided before; they delete and scrub; every row is written by machine/store/decision_rows.py (DecisionRows)
    'deliveries': {'machine/fleet/core.py', 'machine/people/follow_ups.py', 'machine/app/action_runs.py', 'machine/app/browser.py',
                   'machine/app/card_actions.py', 'machine/app/follow_ups.py', 'machine/app/preparation.py',
                   'machine/delivery/deliver.py', 'machine/export/hold.py', 'machine/store/faults.py',
                   'sandbox/load.py', 'machine/app/skills.py',
                   'machine/openclaw_switch.py'},  # the switch marks what is in Telegram for new buttons, in its own process
    'draft_edits': {'machine/graph/core.py'},
    'edits_offered': {'machine/app/review.py'},
    'enrich_prefs': {'machine/security_levels.py'},
    'event_projects': {'machine/graph/board_reviews.py', 'machine/projects/split.py', 'machine/graph/doc_links.py'},  # doc_links takes only its own labels off (a document whose linking messages are gone); Split up moves threads between projects (machine/graph/core.py is at its line budget); graph_board_reviews: Add on a maybe
    'event_search': {'assistant.py'},
    'events': {'sandbox/load.py', 'machine/work_removal.py'},
    'experiments': {'sandbox/load.py'},  # the sandbox's running test: started eleven days ago
    # kept_lessons: detaches a lesson inside the removal's own transaction and deletes unkept ones, also on a plain
    # connection at service start (work_removal.prune), where there is no Store to ask
    'facts': {'machine/learning/kept_lessons.py', 'machine/learning/loop.py', 'machine/app/skills.py',
              'evals/dismissals/run.py',  # the eval's made-up Machine: reasons from twelve days ago, beside notes from old messages
              'evals/review-contradictions/run.py',  # the eval's made-up Machine: a year of saved facts, each from its own day
              'evals/people-facts/run.py',  # the eval's made-up Machine: facts on people's pages, as kept before the pass
              'evals/ask-questions/run.py',  # the eval's made-up Machine: what was learned about its owner, each on its own day
              'evals/own-records/run.py',  # the eval's made-up Machine: a private fact learned from a chat with an AI
              'evals/marketplace-skills/run.py'},  # and rules other AIs saved, dated in the past
    'fault_versions': {'machine/store/faults.py'},
    'faults': {'machine/store/faults.py'},
    'feedback_prompts': {'machine/app/feedback.py'},
    'findings': {'evals/proactive/look-further/drafts.py'},  # the eval's made-up Machine: a to-do that was shown
    'fleet_briefs': {'sandbox/run.py'},
    'fleet_in': {'machine/fleet/requests.py'},
    'fleet_learn_read': {'machine/shared_graph/core.py'},
    'fleet_learn_removed': {'machine/shared_graph/core.py'},
    'fleet_learn_seen': {'machine/shared_graph/core.py'},
    'fleet_learnings': {'machine/shared_graph/core.py'},
    'fleet_meta': {'machine/fleet/family.py', 'machine/fleet/requests.py', 'machine/security_levels.py', 'machine/shared_graph/core.py'},
    'fleet_rules': {'machine/fleet/requests.py'},
    'graph_edits': {'machine/stamps.py', 'machine/graph/publish.py'},  # stamps.removed: a removal fences a build computing from before it (store modules can't import graph); a publish fences older builds
    'graph_events': {'evals/job-moves/run.py',  # its made-up people
                     'evals/what-follows/run.py',  # the eval's made-up Machine: the project its messages are about
                     'machine/graph/publish.py',  # a build's publish, as the changes only (machine/graph/core.py is at its line budget)
                     'evals/marketplace-skills/run.py'},  # the eval's made-up Machine: which messages are whose
    'graph_imports': {'machine/people/crm_import.py'},
    'graph_links': {'machine/graph/publish.py', 'machine/graph/show.py', 'machine/projects/split.py', 'evals/marketplace-skills/run.py'},  # the eval: its made-up members and projects; graph_show: an edit on its page before the next build (machine/graph/core.py is at its line budget); project_split: a person taken off a project it splits up
    'graph_names': {'machine/people/crm.py', 'machine/people/crm_import.py'},
    'graph_nodes': {'evals/job-moves/run.py',  # its made-up people
                    'evals/calendar-guests/run.py',  # the people its owner knows
                    'evals/what-follows/run.py',  # the eval's made-up Machine: the project its messages are about
                    'machine/people/crm.py', 'machine/people/crm_fields.py', 'machine/graph/publish.py', 'machine/graph/show.py',
                    'evals/learning-channels/run.py',  # the eval's made-up Machine: the people its owner knows
                    'evals/learning-older/run.py',  # the eval's made-up Machine: the people its owner knows
                    'evals/learning-useful/run.py',  # the same
                    'evals/graph-filters/run.py',  # a made-up Graph to filter
                    'evals/skill-reads/run.py',  # and the organizations its made-up to-dos are about
                    'evals/people-facts/run.py',  # the people its made-up facts are about
                    'evals/ask-for-ais/open_with.py',  # its made-up company, named as a Machine that only saw mail does
                    'evals/marketplace-skills/run.py'},  # the eval's made-up Machine: the people its owner knows
    'graph_offers': {'assistant.py'},
    'graph_org_asks': {'assistant.py'},
    # Undo of a merge the Machine made puts each side's own rows back as they were (core.py is at its line budget)
    **{t: {'machine/graph/doubles.py'} for t in ('graph_doubles', 'graph_relations', 'person_roles')},
    'graph_role_asks': {'assistant.py'},
    'graph_parted': {'machine/graph/parted.py'},  # its own table; made and forgotten with the Graph's in core.py
    'graph_probable': {'machine/graph/kept.py'},  # what a build keeps for the next one, in its publish (machine/graph/core.py is at its line budget)
    'graph_state': {'machine/graph/resume.py'},  # its kept column only: the record of the published build for the next start (machine/graph/core.py is at its line budget)
    'graph_same': {'machine/graph/publish.py'},
    'graph_touched': {'machine/graph/follow.py'},  # its triggers on a message's words and projects, made with graph_about's; fill.py imports it
    'graph_unnamed': {'machine/graph/publish.py'},
    'identity_names': {'assistant.py', 'evals/learning-channels/run.py', 'evals/historical-revisit/run.py', 'evals/proactive/look-further/run.py'},  # the evals' made-up Slack members' names
    'slack_members': {'evals/learning-channels/run.py'},  # the eval's made-up Slack: who is in the owner's company and who is a guest
    'manual_nodes': {'machine/people/crm_import.py'},
    'meeting_moves': {'assistant.py'},
    'meeting_writes': {'machine/app/meeting_writes.py'},
    'merge_effects': {'machine/app/action_runs.py'},
    'messages': {'telegram_mirror.py'},
    'milestones': {'machine/store/reveals.py',  # when a receipt last played: one row, a Store mixin like done_milestones
                   'machine/app/first_look.py', 'machine/app/preparation.py', 'evals/proactive/look-further/play.py',  # the eval's made-up import
                   'machine/app/setup_nudge.py'},  # setup_nudge: today's suggestion, read and kept in one transaction
    'network_people': {'machine/graph/core.py'},
    'network_request_nodes': {'machine/fleet/network.py'},
    'org_edits': {'machine/people/crm.py', 'machine/people/crm_import.py'},
    'org_profiles': {'machine/sources/enrichment.py', 'sandbox/load.py'},
    'outbox': {'telegram_mirror.py'},
    'person_edits': {'machine/people/contact_share.py', 'machine/people/crm_import.py'},
    'person_orgs': {'machine/people/crm_import.py', 'machine/graph/doubles.py'},
    'person_photos': {'machine/sources/enrichment.py'},
    'person_profiles': {'machine/people/bounces.py', 'machine/sources/enrichment.py'},
    'photo_asks': {'telegram_mirror.py'},
    'preparation_calls': {'retention.py'},
    'preparation_runs': {'evals/calendar-guests/run.py',  # its made-up Machine: a run that is over
                         'assistant.py', 'machine/app/action_runs.py', 'machine/app/preparation.py'},
    'preparations': {'machine/people/follow_ups.py', 'machine/app/action_runs.py', 'machine/app/preparation.py',
                     'machine/runs/preparation_state.py'},
    'profile_runs': {'machine/fleet/learnings.py', 'machine/learning/loop.py', 'machine/app/card_actions.py', 'machine/app/fleet.py',
                     'machine/app/profile.py', 'retention.py', 'machine/app/skills.py', 'machine/learning/team_learnings.py'},
    'project_moves': {'machine/people/crm_import.py', 'machine/people/follow_ups.py'},
    'project_people': {'machine/projects/split.py'},  # Split up moves people between projects (machine/graph/core.py is at its line budget)
    'projects': {'machine/people/crm.py', 'machine/people/crm_import.py', 'machine/people/follow_ups.py', 'machine/graph/board_reviews.py', 'machine/app/graph_actions.py', 'machine/projects/about.py', 'machine/projects/next.py', 'machine/projects/org_checks.py', 'machine/projects/split.py', 'sandbox/load.py', 'evals/marketplace-skills/run.py'},  # the eval: its made-up projects; project_about: only its about_* columns; project_next: the board's next step and its review (machine/graph/core.py is at its line budget); project_org_checks: org, org_by; project_split: the projects it makes, on the original's board
    'promises': {'machine/graph/core.py', 'machine/app/mail.py', 'machine/app/promise_checks.py', 'sandbox/load.py',
                 'evals/what-follows/run.py',  # the eval's made-up Machine: what its owner promised before something changed
                 'evals/priority/run.py'},  # the eval's made-up promise of the owner's on an item (its set has no reply to record one from)
    'push_subscriptions': {'machine/app/notifications.py', 'machine/delivery/push.py', 'machine/export/hold.py'},
    'recap_items': {'machine/app/recap.py'},
    'recaps': {'machine/app/recap.py'},
    'record_owners': {'machine/people/crm_import.py'},
    'review_runs': {'machine/app/review.py', 'sandbox/load.py'},
    # kept_lessons: only deletes the 'Draft rule' line of a held rule that is removed or expires (it holds the rule's
    # text), also on a plain connection at service start (work_removal.prune), where there is no Store to ask
    'rule_changes': {'machine/learning/kept_lessons.py', 'machine/learning/loop.py', 'machine/app/recap.py', 'machine/app/skills.py'},
    'skill_clusters': {'machine/app/skills.py'},
    'skills': {'sandbox/load.py'},
    'suggestions': {'machine/fleet/core.py', 'machine/people/follow_ups.py', 'machine/graph/core.py', 'machine/app/action_runs.py', 'machine/app/feedback.py',
                    'machine/app/mail.py', 'machine/app/new_cards.py', 'machine/app/promise_checks.py',
                    'machine/delivery/deliver.py', 'machine/store/faults.py', 'sandbox/load.py', 'sandbox/ahead.py', 'machine/app/skills.py',  # ahead: made-up drafts
                    'machine/work_removal.py', 'evals/dismissals/run.py', 'evals/marketplace-skills/run.py'},  # the eval's made-up Machine: ready drafts on its to-dos
    'sync_activity': {'retention.py', 'sandbox/load.py'},
    'talk_lines': {'evals/calendar-guests/run.py'},  # what its owner said aloud
    'team_learning_prefs': {'machine/security_levels.py'},
    'thread_snoozes': {'machine/app/action_runs.py', 'machine/app/workers.py'},
    'voices': {'machine/learning/loop.py', 'evals/marketplace-skills/run.py'},  # the eval's made-up Machine: how its owner writes
}


def sql_strings(found):
    """(line, text) of every string in the module that isn't a docstring; an f-string's holes become {}."""
    docs = set()
    for node in found:
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                docs.add(id(first.value))
    parts = set()
    for node in found:
        if isinstance(node, ast.JoinedStr):
            parts.update(id(v) for v in node.values)
            yield node.lineno, ''.join(v.value if isinstance(v, ast.Constant) else '{}' for v in node.values)
    skip = docs | parts
    for node in found:
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in skip:
            yield node.lineno, node.value


# The Store moves out of assistant.py in parts (refactor PRs 13-18). Until it is whole in machine/store/, its parts
# are one owner with assistant.py: a table the Store creates or writes from one of them is assistant.py's, as before.
STORE_PARTS = {'machine/store/cards.py', 'machine/store/core.py', 'machine/store/decisions.py', 'machine/store/events.py',
               'machine/store/facts.py', 'machine/store/first_look.py', 'machine/store/machine_cards.py', 'machine/store/profile.py', 'machine/store/promises.py',
               'machine/store/review.py', 'machine/store/views.py', 'machine/store/voices.py', 'machine/store/whats_new.py',
               'machine/store/done_milestones.py', 'machine/store/done_tally.py', 'machine/store/trip_line.py', 'machine/store/outcomes.py', 'machine/store/reply_waits.py', 'machine/store/review_whys.py', 'machine/store/todo_moves.py', 'machine/store/after_doc.py', 'machine/store/send_later.py', 'machine/store/steering.py',
               'machine/store/done_checks.py', 'machine/store/result_checks.py', 'machine/store/decision_rows.py', 'machine/store/row_sides.py', 'machine/main.py'}  # Store and App themselves, out of assistant.py

for made_up in ('promises', 'suggestions'):  # how the reply to a made-up customer stands: drafted, sent, its promise done
    OTHER_WRITERS.setdefault(made_up, set()).add('evals/ask-for-ais/open_with.py')
for made_up in ('checkpoints', 'goals', 'org_profiles', 'projects', 'promises', 'routines', 'suggestions'):  # the Pages eval's made-up company and household
    OTHER_WRITERS.setdefault(made_up, set()).add('evals/pages/world.py')


# Tables another program makes, never The Machine: the module that may write each, or the ones (and no module creates them).
# OpenClaw's auth store cells (machine/credentials/openclaw_side.py CELL_SQL), and SQLite's own list of row ids, which
# the Store's connection writes nothing to, to take the write lock (machine/timing.py SCHEMA_CHECK).
OTHER_PROGRAM_TABLES = {
    'auth_profile_store': 'machine/credentials/openclaw_side.py',
    'config_machine_state': 'machine/credentials/openclaw_side.py',
    'sqlite_sequence': ('evals/one-turn/run.py', 'machine/timing.py'),  # the eval: its made-up Machine has gaps in its ids
}


@functools.lru_cache(maxsize=None)
def schema_and_writes(other_programs=False):
    """({table: {module: line}} of CREATE TABLE, {table: {module: line}} of INSERT/REPLACE/UPDATE/DELETE), for every
    module outside tests/. Statements with a computed table name (f'DELETE FROM {table}') aren't seen. STORE_PARTS
    count as assistant.py. OTHER_PROGRAM_TABLES are left out, unless other_programs."""
    creates, writes = {}, {}
    for path in python_files(tests=False):
        name = 'assistant.py' if path in STORE_PARTS else path
        for line, text in answers(path)['strings']:
            if not SQL_WORD.search(text):
                continue
            for m in CREATE.finditer(text):
                creates.setdefault(m.group(1), {}).setdefault(name, line)
            for m in WRITE.finditer(text):
                if text[m.end():m.end() + 1] != '.':  # temp.x, main.x
                    writes.setdefault(m.group(1) or m.group(2), {}).setdefault(name, line)
    for found in (creates, writes):  # tables of a database in memory: only those a page's queries read (page_query.VIEWS), only in that module
        for table in page_query.VIEWS:
            for path in ('machine/knowledge/page_query.py', 'machine/knowledge/page_views.py'):
                found.get(table, {}).pop(path, None)
            if not found.get(table, True):
                del found[table]
    if not other_programs:
        for table in OTHER_PROGRAM_TABLES:
            creates.pop(table, None)
            writes.pop(table, None)
    return creates, writes


def owner(table, creates):
    if table in SHARED_SCHEMA:
        return SHARED_SCHEMA[table][0]
    found = creates.get(table) or {}
    return next(iter(found)) if len(found) == 1 else None


def code_map_rows():
    """(domain, modules cell, tables cell) of each row of docs/code-map.md's "Modules and the tables they own"."""
    text = (ROOT / 'docs' / 'code-map.md').read_text(encoding='utf-8')
    section = text[text.index('## Modules and the tables they own'):text.index('\n## ', text.index('## Modules and the tables they own') + 3)]
    rows = []
    for line in section.splitlines():
        cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
        if line.startswith('| ') and len(cells) == 3 and cells[0] != 'domain' and not set(cells[0]) <= set('-: '):
            rows.append(tuple(cells))
    return rows


def module_named(module, cell):
    """Whether a modules cell names a module path ('fleet.py', 'machine/stamps.py'): as `fleet`, `machine/stamps.py` or
    `machine/stamps`. Store and App's parts count as assistant.py (STORE_PARTS)."""
    names = set(re.findall(r'`([A-Za-z0-9_./*]+)`', cell))
    stem = module[:-3] if module.endswith('.py') else module
    return bool({module, stem} & names) or ('/' not in module and stem in names)


def outside_parentheses(text):
    """text without what's in parentheses: notes such as (graph) or (`chats`, ...) of another database."""
    out, depth = [], 0
    for ch in text:
        if ch == '(':
            depth += 1
        elif ch == ')' and depth:
            depth -= 1
        elif not depth:
            out.append(ch)
    return ''.join(out)


# --- tests -----------------------------------------------------------------------------------------------------------

# Aikido's code scan skips big files (some just over 500 KiB already go unscanned), so a page or script that big
# ships unchecked. Shipped .html, .css, .js and .mjs files (tests aside) stay under SCAN_LIMIT, with room to spare. The
# dashboard's source has smaller budgets by kind (BUDGETS): dashboard.html holds the order of its parts, and each part in
# dashboard/ one area's script, styles or markup (docs/code-map.md). OVER_BUDGET lists today's bigger files with a
# ceiling that may only come down: one that grows fails, and one back under its budget fails until it's removed.
SCAN_LIMIT = 450 * 1024
BUDGETS = {'dashboard.html': 24 * 1024, 'dashboard/*.js': 160 * 1024, 'dashboard/*.css': 64 * 1024,
           'dashboard/*.html': 32 * 1024}
OVER_BUDGET = {}
# What a phone downloads before To-dos shows: the first load (the page and its main script, without the parts that load
# when first needed, dashboard_parts.LAZY), and each of those groups when it's first opened. Counted as gzip of the text
# without its whole-line comments (served_size), so a comment costs nothing and only shipped code counts.
# dashboard/budgets.json holds their budgets: about 3% over the size when they were set (at least 500 bytes). They don't
# follow the size down; a weekly look can lower them. Don't raise one for a feature: a new page, panel, dialog or
# anything that only runs once the owner opens or clicks something goes in a part that loads when first needed
# (dashboard_parts.LAZY, lazyRun in shell-core.js). Only a change to what To-dos draws first raises the first load's,
# on purpose, in a pull request that says why. Their history is in git.
SIZE_BUDGETS = ROOT / 'dashboard' / 'budgets.json'
WHOLE_LINE_COMMENT = re.compile(r'^[ \t]*(?://[^\n]*|/\*(?:[^*]|\*(?!/))*\*/[ \t]*)\n', re.M)


def served_size(text):
    """Bytes of text gzipped (level 9, as the service compresses it at best), without its whole-line // and /* */
    comments: what a change adds to a download, comments aside. The dashboard comes here without any
    (machine/web/comments.py, as it is served)."""
    return len(gzip.compress(WHOLE_LINE_COMMENT.sub('', text).encode('utf-8'), 9, mtime=0))


def budget(name):
    """The size a shipped file stays under: its kind's budget in the dashboard's source, SCAN_LIMIT elsewhere."""
    if name in BUDGETS:
        return BUDGETS[name]
    folder, _, file = name.rpartition('/')
    return BUDGETS.get(f'{folder}/*.{file.rpartition(".")[2]}', SCAN_LIMIT) if folder == 'dashboard' else SCAN_LIMIT


# Python files: the same scan limit, and a line budget that keeps a module small enough to read and review. A new
# module that would go over is split first. PY_OVER_BUDGET lists today's bigger files with (lines, bytes) ceilings
# that may only come down: a file that grows past its ceiling fails; one that shrinks more than PY_RATCHET_SLACK under
# it fails until the ceiling is lowered to its new size (round up a little); one back under the budget fails until its
# entry is removed. Each pull request that moves code out of assistant.py lowers its ceiling. Tests aside.
PY_LINE_BUDGET = 2_500
PY_BYTE_BUDGET = 450 * 1024
PY_RATCHET_SLACK = (500, 50_000)
PY_OVER_BUDGET = {
    'machine/fleet/core.py': (3_800, PY_BYTE_BUDGET),
    'machine/graph/core.py': (4_300, PY_BYTE_BUDGET),
    'onboarding.py': (3_100, PY_BYTE_BUDGET),
    'machine/shared_graph/core.py': (3_200, PY_BYTE_BUDGET),
}


def python_sizes():
    """{file: (lines, bytes)} of every Python file outside tests/."""
    out = {}
    for name in python_files(tests=False):
        data = (ROOT / name).read_bytes()
        out[name] = (data.count(b'\n'), len(data))
    return out


def py_budget_problems(sizes, over=None, budget=None, slack=PY_RATCHET_SLACK):
    """[problem] for files over the budget or their ceiling, and PY_OVER_BUDGET entries to lower or remove."""
    over = PY_OVER_BUDGET if over is None else over
    budget = (PY_LINE_BUDGET, PY_BYTE_BUDGET) if budget is None else budget
    problems = []
    for name, size in sorted(sizes.items()):
        limit = over.get(name, budget)
        for what, have, most in zip(('lines', 'bytes'), size, limit):
            if have > most:
                hint = ('split it (docs/code-map.md); the ceiling in PY_OVER_BUDGET only comes down' if name in over
                        else 'split it into modules (docs/code-map.md)')
                problems.append(f'{name} has {have} {what}, over {most}: {hint}')
    for name, limit in sorted(over.items()):
        size = sizes.get(name)
        if size is None:
            problems.append(f'{name} is gone: take it out of PY_OVER_BUDGET')
            continue
        if all(have <= most for have, most in zip(size, budget)):
            problems.append(f'{name} is within the budget now ({size[0]} lines, {size[1]} bytes): take it out of '
                            'PY_OVER_BUDGET')
            continue
        for what, have, most, room, base in zip(('lines', 'bytes'), size, limit, slack, budget):
            if most > base and have < most - room:
                problems.append(f'{name} is down to {have} {what}: lower its ceiling in PY_OVER_BUDGET from {most} to '
                                f'about {have}')
    return problems


def shipped_sizes():
    skip = {'.git', 'node_modules', 'tests', '__pycache__', 'target'}
    return {str(path.relative_to(ROOT)): path.stat().st_size for path in ROOT.rglob('*')
            if path.suffix in {'.html', '.css', '.js', '.mjs'} and path.is_file() and not skip & set(path.relative_to(ROOT).parts)}


class Architecture(unittest.TestCase):
    def test_every_global_name_is_defined_or_imported(self):
        for name in python_files():
            with self.subTest(module=name):
                missing = undefined_names((ROOT / name).read_text(encoding='utf-8'), name)
                self.assertEqual(missing, [], f'{name} uses names it never defines or imports (name, first line): '
                                              f'{missing}. Import them where the code now lives.')

    def test_the_name_check_finds_what_a_move_leaves_behind(self):
        source = ('import os\nX = 1\ndef f(a):\n    global Y\n    Y = 2\n    return os, X, Y, gone(a), [z for z in a if q]\n'
                  'class C:\n    attr = in_class\n    def m(self):\n        return C, (lambda: in_lambda)\n'
                  'def g():\n    def inner():\n        return outer + deep\n    outer = 1\n    return inner\n')
        self.assertEqual(undefined_names(source), [('deep', 13), ('gone', 6), ('in_class', 8), ('in_lambda', 10), ('q', 6)])

    def test_no_new_module_loads_assistant(self):
        found = {}
        for name in python_files(tests=False):
            if name == 'assistant.py':
                continue
            lines = answers(name)['loads assistant']
            if lines:
                found[name] = lines
        new = sorted(set(found) - set(LOADS_ASSISTANT))
        self.assertEqual(new, [], f'{new} load assistant.py (lines {[found[n] for n in new]}). Nothing new may: move what '
                                  'they need out of assistant.py into a module both import (docs/code-map.md).')
        gone = sorted(set(LOADS_ASSISTANT) - set(found))
        self.assertEqual(gone, [], f'{gone} no longer load assistant.py: remove them from LOADS_ASSISTANT in this file.')

    def test_nothing_imports_a_moved_modules_stand_in(self):
        # A root module moved into machine/ keeps a stand-in at its old path for a service still on the release before
        # an update (docs/code-map.md); the code and tests import the new path, so the stand-ins can go on their date.
        stand_ins = {path.stem for path in ROOT.glob('*.py') if STAND_IN.search(path.read_text(encoding='utf-8'))}
        found = {name: lines for name in python_files() if name.removesuffix('.py') not in stand_ins  # not kept: only this looks at the tests too, and they took a gigabyte
                 for lines in [loads_module(nodes.__wrapped__(name), lambda m: m.split('.')[0] in stand_ins)] if lines}
        self.assertEqual(found, {}, 'import the moved module from machine/, not its stand-in at the root')

    def test_assistant_is_frozen(self):
        bound, own = assistant_bindings()
        self.assertEqual(sorted(own - ASSISTANT_OWN), [], 'no new code in assistant.py: put it in its own module '
                                                         '(docs/code-map.md, Moving code out of assistant.py)')
        self.assertLessEqual(len(bound), ASSISTANT_NAMES, 'assistant.py binds a new name: import it from its own module '
                                                          'where it is used instead of handing it out through assistant.py')
        self.assertEqual(len(bound), ASSISTANT_NAMES, f'assistant.py binds {len(bound)} names now: lower ASSISTANT_NAMES '
                                                      'in tests/test_architecture.py to match')

    def test_only_assistant_imports_the_app_mixins(self):
        for name in python_files(tests=False):
            if name in ('assistant.py', 'machine/main.py'):  # main.py composes App; assistant.py re-exports the mixins
                continue
            lines = answers(name)['loads parts']
            with self.subTest(module=name):
                self.assertEqual(lines, [], f'{name} imports a part of App (*_app.py, APP_PARTS); only machine/main.py composes them')

    def test_each_table_is_created_by_one_module(self):
        creates, _ = schema_and_writes()
        for table, modules in sorted(creates.items()):
            with self.subTest(table=table):
                if table in SHARED_SCHEMA:
                    first, others = SHARED_SCHEMA[table]
                    self.assertEqual(set(modules), {first} | others, f'{table}: update SHARED_SCHEMA in this file')
                else:
                    self.assertEqual(len(modules), 1, f'{table} is created in {sorted(modules)}. One module owns a table '
                                                      'and creates it in its ensure(db); the others call that.')

    def test_every_table_the_graph_setup_reads_moves_the_publish_fence(self):
        """The Graph setup (machine/graph/setup.py prepare, and all it calls in machine/graph/core.py, machine/own_addresses.py and itself)
        reads the owner's identities before the build's snapshot opens: each table it reads is in graph.GRAPH_WATCHED,
        so a write to it meanwhile (a sync keeping the owner's number, a choice in Settings) sends the build back."""
        from machine.graph import core as graph
        from machine.graph import setup
        modules = {'graph': 'machine/graph/core.py', 'own_addresses': 'machine/own_addresses.py', 'setup': 'machine/graph/setup.py',
                   'owner_identity': 'machine/owner_identity.py'}
        defs, handed = {}, {}  # handed: graph.Owner is owner_identity's
        for module, name in modules.items():
            source = (ROOT / name).read_text(encoding='utf-8')
            for node in ast.parse(source).body:
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                    defs[module, node.name] = node
                elif isinstance(node, ast.ImportFrom) and (node.module or '').removeprefix('machine.') in modules:
                    handed |= {(module, a.asname or a.name): (node.module.removeprefix('machine.'), a.name) for a in node.names}
        todo, seen, text = [('setup', 'prepare')], set(), []
        while todo:
            key = todo.pop()
            key = handed.get(key, key)
            if key in seen or key not in defs:
                continue
            seen.add(key)
            for inner in ast.walk(defs[key]):
                if isinstance(inner, ast.Constant) and isinstance(inner.value, str):
                    text.append(inner.value)
                elif isinstance(inner, ast.Attribute) and isinstance(inner.value, ast.Name) and inner.value.id in modules:
                    todo.append((inner.value.id, inner.attr))
                elif isinstance(inner, ast.Name):
                    todo.append((key[0], inner.id))
        read = set(re.findall(r'\b(?:FROM|JOIN)\s+([a-z_][a-z0-9_]*)\b', ' '.join(text))) - {
            'json_each', 'pragma_table_info', 'sqlite_master', 'graph_edits'}  # graph_edits: the fence itself
        # org_profiles: an enrichment cache whose unusable rows the setup clears; nothing about the owner comes from it
        self.assertTrue({'own_address_choices', 'owner_numbers', 'own_domains'} <= read, read)  # the scan finds them
        self.assertEqual(sorted(read - set(graph.GRAPH_WATCHED) - {'org_profiles'}), [])
        self.assertEqual(sorted(set(graph.OWNER_TABLES) - set(graph.GRAPH_WATCHED)), [])

    def test_only_the_owner_writes_a_table(self):
        creates, writes = schema_and_writes()
        for table, modules in sorted(writes.items()):
            first = owner(table, creates)
            with self.subTest(table=table):
                self.assertIsNotNone(first, f'{table} is written ({sorted(modules)}) but no module creates it')
                for module, line in sorted(modules.items()):
                    if module != first and module not in OTHER_WRITERS.get(table, ()):
                        if table == 'events':
                            self.fail(f'{module}:{line} writes events, the sealed table: only the Store and App may '
                                      '(tests/test_message_seal.py). Call the Store method that does it.')
                        self.fail(f'{module}:{line} writes table {table}, which {first} owns. Call a function of '
                                  f'{first} that does it (add one there if needed). Only if that can\'t be, add '
                                  f'{module!r} to OTHER_WRITERS[{table!r}] in tests/test_architecture.py and say why '
                                  'in the pull request (docs/code-map.md).')

    def test_the_tables_of_a_page_are_in_memory_only(self):
        """schema_and_writes leaves out page_query.VIEWS, as they're gone with the page: that module opens no database on disk, and no stored table has such a name."""
        source = (ROOT / 'machine/knowledge/page_query.py').read_text()
        self.assertEqual(re.findall(r'sqlite3\.connect\(([^,)]*)', source), ["':memory:'"])
        self.assertNotIn('connect(', (ROOT / 'machine/knowledge/page_views.py').read_text())
        creates, writes = schema_and_writes()
        self.assertEqual(sorted(set(page_query.VIEWS) & (set(creates) | set(writes))), [])

    def test_another_programs_tables_have_one_writer_and_no_creator(self):
        creates, writes = schema_and_writes(other_programs=True)
        for table, modules in sorted(OTHER_PROGRAM_TABLES.items()):
            with self.subTest(table=table):
                self.assertNotIn(table, creates, f'{table} is another program\'s table: The Machine never creates it')
                self.assertEqual(sorted(writes.get(table, {})), [modules] if isinstance(modules, str) else sorted(modules), f'only {modules} write {table}')

    def test_listed_other_writers_still_write(self):
        creates, writes = schema_and_writes()
        for table, modules in sorted(OTHER_WRITERS.items()):
            with self.subTest(table=table):
                stale = sorted(modules - set(writes.get(table, {})))
                self.assertEqual(stale, [], f'{stale} no longer write {table}: remove them from OTHER_WRITERS[{table!r}]')
                self.assertNotIn(owner(table, creates), modules, f'{table}: its owner is listed as another writer')

    def test_the_code_map_names_each_table_owner(self):
        """docs/code-map.md's owner table, checked against the code (--owners): every module that owns a table is in a
        row, each table it names is owned by a module of that row (a name ending in * by at least one), and "the rest
        of its N" is assistant.py's count. The domains and notes stay hand-written."""
        creates, writes = schema_and_writes()
        owners = {table: owner(table, creates) for table in set(creates) | set(writes)}
        problems, listed = [], set()
        for domain, modules, tables in code_map_rows():
            mine = {module for module in set(owners.values()) if module and module_named(module, modules)}
            listed |= mine
            names = set(re.findall(r'`([a-z0-9_*]+)`', outside_parentheses(tables)))
            for name in sorted(names - {pathlib.Path(module).stem for module in mine}):
                hits = [t for t in owners if fnmatch.fnmatchcase(t, name)]
                if not hits:
                    problems.append(f'{domain}: `{name}` is no table')
                elif not any(owners[t] in mine for t in hits):
                    problems.append(f'{domain}: `{name}` is owned by {sorted({owners[t] for t in hits})}, not by this row')
                elif '*' not in name and owners[hits[0]] not in mine:
                    problems.append(f'{domain}: `{name}` is owned by {owners[hits[0]]}, not by this row')
            rest = re.search(r'the rest of its (\d+)', tables)
            if rest and int(rest.group(1)) != sum(1 for module in owners.values() if module == 'assistant.py'):
                problems.append(f'{domain}: "the rest of its {rest.group(1)}" is not assistant.py\'s count (--owners)')
        unlisted = sorted({m for m in owners.values() if m and m not in listed and not m.startswith('sandbox/')})
        problems += [f'{module} owns tables but is in no row' for module in unlisted]
        self.assertEqual(problems, [], 'update the table in docs/code-map.md ("Modules and the tables they own"); '
                                       '`python3 tests/test_architecture.py --owners` lists the owners')

    def test_the_table_scan_sees_writes(self):
        tree = ast.parse('def f(db):\n    """INSERT INTO docs_only"""\n    db.execute("INSERT OR REPLACE INTO a(x) VALUES(1)")\n'
                         '    db.execute(f"UPDATE b SET x={1} WHERE y=1")\n    db.execute("DELETE FROM temp.c")\n'
                         '    db.execute("REPLACE INTO d VALUES(1)")\n    db.execute("UPDATE OR IGNORE e SET x=1 ON CONFLICT DO UPDATE SET x=2")\n')
        found = sorted(m.group(1) or m.group(2) for _, text in sql_strings(list(ast.walk(tree))) for m in WRITE.finditer(text)
                       if text[m.end():m.end() + 1] != '.')
        self.assertEqual(found, ['a', 'b', 'd', 'e'])

    def test_shipped_pages_and_scripts_stay_small_enough_to_scan(self):
        sizes = shipped_sizes()
        self.assertIn('dashboard.html', sizes)
        for name, size in sizes.items():
            with self.subTest(file=name):
                limit = OVER_BUDGET.get(name, budget(name))
                part = ' into another <area>-<what> part next to it (docs/code-map.md)' if name.startswith('dashboard') else ''
                self.assertLessEqual(size, limit, f'{name} is {size} bytes, over {limit}: split it{part} (the scanner skips '
                                                  'big files, and small parts merge and review better)')
        for name, ceiling in OVER_BUDGET.items():
            with self.subTest(listed=name):
                self.assertGreater(sizes.get(name, 0), budget(name), f'{name} is under its budget now: take it out of OVER_BUDGET')
                self.assertGreater(ceiling, budget(name))
        self.assertEqual(budget('dashboard/todos-x.css'), 64 * 1024)
        self.assertEqual(budget('dashboard/todos-x.html'), 32 * 1024)
        self.assertEqual(budget('dashboard/todos-x.js'), 160 * 1024)
        self.assertEqual(budget('sw.js'), SCAN_LIMIT)

    def test_the_served_dashboard_stays_under_its_ceilings(self):
        budgets = json.loads(SIZE_BUDGETS.read_text(encoding='utf-8'))
        first, lazy = dashboard_parts.assemble_split(ROOT, clean=comments.clean)  # as machine/web/serving.py sends it: no comments
        size = served_size(first)
        self.assertLessEqual(size, budgets['first_load'], f'The dashboard\'s first load is {size} bytes gzipped, over '
                             f'its budget ({budgets["first_load"]}, first_load in dashboard/budgets.json): every phone '
                             'downloads it before To-dos shows. Make it smaller, load a part when first needed '
                             '(dashboard_parts.LAZY), or raise the budget on purpose in a pull request that says why.')
        self.assertEqual(sorted(lazy), sorted(budgets['lazy']), 'every LAZY group has a budget in dashboard/budgets.json')
        for group, script in lazy.items():
            with self.subTest(group=group):
                size = served_size(script)
                self.assertLessEqual(size, budgets['lazy'][group], f'The {group} part that loads when first needed is '
                                     f'{size} bytes gzipped, over its budget ({budgets["lazy"][group]}, in '
                                     'dashboard/budgets.json): make it smaller, or raise its budget on purpose in a '
                                     'pull request that says why.')

    def test_the_size_measure_leaves_out_whole_line_comments_only(self):
        code = 'let a = 1; // kept: not a whole line\nconst u = "http://x";\n'
        commented = ('  // a whole-line comment\n' + code + '/* one\n   more */\n\t/* a rule */  \n'
                     '/* not whole */ b();\n')
        self.assertEqual(WHOLE_LINE_COMMENT.sub('', commented), code + '/* not whole */ b();\n')
        self.assertEqual(served_size(commented), served_size(code + '/* not whole */ b();\n'))
        self.assertLess(served_size(code), served_size(code + 'b();\n'))

    def test_python_files_stay_within_the_budget(self):
        sizes = python_sizes()
        self.assertIn('assistant.py', sizes)
        self.assertEqual(py_budget_problems(sizes), [])

    def test_the_budget_is_a_ratchet(self):
        over, budget, slack = {'big.py': (3000, 100)}, (2500, 100), (200, 20)
        check = functools.partial(py_budget_problems, over=over, budget=budget, slack=slack)
        self.assertEqual(check({'big.py': (2950, 50), 'small.py': (2500, 100)}), [])
        self.assertIn('over 3000', check({'big.py': (3001, 50)})[0])          # it grew
        self.assertIn('over 2500', check({'big.py': (2950, 50), 'new.py': (2501, 10)})[0])  # a new one too big
        self.assertIn('over 100', check({'big.py': (2950, 50), 'new.py': (10, 101)})[0])
        self.assertIn('lower its ceiling', check({'big.py': (2700, 50)})[0])  # it shrank: the ceiling follows
        self.assertIn('take it out', check({'big.py': (2400, 50)})[0])        # back within the budget
        self.assertIn('is gone', check({})[0])

    def test_every_machine_area_declares_its_layer(self):
        areas = {p.stem for p in (ROOT / 'machine').glob('*.py') if p.stem != '__init__'}
        areas |= {p.parent.name for p in (ROOT / 'machine').glob('*/__init__.py')}
        self.assertLessEqual({'owner_error', 'store'}, areas)
        self.assertEqual(sorted(areas - set(MACHINE_LAYERS)), [], 'declare LAYER = <n> at the top of each')
        self.assertEqual(MACHINE_LAYERS['owner_error'], 0)
        self.assertEqual(MACHINE_LAYERS['store'], 2)  # a package declares it in its __init__.py

    def test_machine_modules_import_down_the_layers(self):
        for name in python_files(tests=False):
            if name.startswith('machine/'):
                with self.subTest(module=name):
                    self.assertEqual(machine_layer_problems(name, (ROOT / name).read_text(encoding='utf-8')), [])

    def test_the_layer_check_finds_upward_imports(self):
        found = machine_layer_problems('machine/sources/slack.py', (
            'import os\nimport graph\nfrom machine import config\nfrom machine.text import x\nfrom . import gmail\n'
            'from .gmail import y\nfrom ..store import Store\nimport machine.web.handler\nfrom machine import app, text\n'
            'def f():\n    from machine.delivery import push\n    from machine.nowhere import z\nfrom machine.chat import *\n'))
        self.assertEqual([line for line, _ in found], [7, 8, 9, 11, 12, 13], found)
        self.assertIn('layer 1) imports machine.store (layer 2)', found[0][1])
        self.assertEqual(machine_layer_problems('machine/store/__init__.py', 'from . import cards\nfrom .. import config\n'), [])
        self.assertIn('no layer', machine_layer_problems('machine/newthing.py', 'x = 1\n')[0][1])
        self.assertTrue(machine_layer_problems('machine/__init__.py', 'from . import store\n'))
        self.assertEqual(machine_layer_problems('machine/__init__.py', ''), [])

    def test_todo_statuses_are_named_from_todo_states(self):
        for name in python_files(tests=False):
            if name != TODO_STATES_FILE:
                with self.subTest(module=name):
                    self.assertEqual(todo_status_literals((ROOT / name).read_text(encoding='utf-8'), name), [],
                                     f'{name}: name a group from {TODO_STATES_FILE} instead')

    def test_the_todo_status_check_finds_spelled_out_lists(self):
        found = todo_status_literals(
            "OPEN = ('pending', 'snoozed')\nif s in ['completed', 'rejected']:\n    pass\n"
            "db.execute(\"SELECT id FROM suggestions WHERE status IN ('accepted','instructions')\")\n"
            "db.execute(f\"SELECT 1 WHERE s.status NOT IN ('completed','rejected') AND x={x}\")\n"
            "ok = ('snoozed',), ('queued', 'running'), (todo_states.PENDING, todo_states.PREPARED)\n"
            "db.execute(\"SELECT 1 WHERE status IN ('pending','declined')\")\n")
        self.assertEqual([line for line, _ in found], [1, 2, 4, 5], found)
        sys.path.insert(0, str(ROOT))
        from machine import todo_states
        self.assertEqual(set(todo_states.ALL), TODO_STATUSES)
        self.assertEqual(todo_states.sql(todo_states.NOT_STARTED, todo_states.REJECTED), "('pending','snoozed','rejected')")
        with self.assertRaises(ValueError):
            todo_states.sql('pending', "x') OR 1=1 --")

    def test_the_page_scripts_ask_the_todo_groups(self):
        # the page as served, its parts included; its own JSON (the groups themselves) aside
        page = re.sub(r'<script id="source-kinds" type="application/json">.*?</script>', '', dashboard_parts.assemble(ROOT), flags=re.S)
        self.assertIn('const TODO=', page)
        self.assertEqual(js_todo_status_lists(page), [],
                         f'the dashboard: ask a group the page carries (TODO.CLOSED, ...) from {TODO_STATES_FILE} instead')
        found = js_todo_status_lists("a=['completed','rejected'].includes(x);\nb=[ \"accepted\", 'instructions' ];\n"
                                     "c=['queued','running'];d=['snoozed'];e=TODO.CLOSED;f=['pending','declined'];\n")
        self.assertEqual([line for line, _ in found], [1, 2], found)
        self.assertEqual(js_todo_status_lists("x=[`prepared`,`completed`]"), [(1, '[`prepared`,`completed`]')])

    def test_the_page_carries_every_todo_group(self):
        from machine import todo_states
        groups = json.loads(dashboard_parts.kinds_json(ROOT))['todo']
        self.assertEqual(groups['ALL'], list(todo_states.ALL))
        self.assertEqual(groups['CLOSED'], list(todo_states.CLOSED))
        self.assertEqual(set(groups), {n for n, v in vars(todo_states).items() if n.isupper() and isinstance(v, tuple) and v
                                       and isinstance(v[0], str) and set(v) <= set(todo_states.ALL)})
        self.assertNotIn('MOVES', groups)
        used = set(re.findall(r'\bTODO\.([A-Z_]+)', dashboard_parts.assemble(ROOT)))
        self.assertTrue(used and used <= set(groups), used - set(groups))

    def test_no_module_builds_a_dashboard_link_by_hand(self):
        for line in ("f'https://{config[\"dashboard_host\"]}'", "host = config['dashboard_host']; link = 'https://' + host"):
            self.assertRegex(line, HAND_BUILT_LINK)
        found = [f'{name}:{number}' for name in python_files(tests=False) if name not in LINK_BUILDERS
                 and not name.startswith(('scripts/', 'sandbox/'))
                 for number, line in enumerate((ROOT / name).read_text(encoding='utf-8').splitlines(), 1)
                 if HAND_BUILT_LINK.search(line)]
        self.assertEqual(found, [], 'build the link with machine.dashboard_link (dashboard_link or dashboard_address)')

    def test_one_table_names_the_languages(self):
        found = [name for name in python_files(tests=False) if name != LANGUAGE_FILE and not name.startswith(('scripts/', 'sandbox/'))
                 and SPELLED_LANGUAGE.search((ROOT / name).read_text(encoding='utf-8'))]
        self.assertEqual(found, [], 'name a language from locale_prefs.LANGUAGE_TABLE')
        self.assertRegex("{'nl': 'Dutch'}", SPELLED_LANGUAGE)
        self.assertRegex('{"pt-BR": "Portuguese", "zh-CN": "Chinese"}', SPELLED_LANGUAGE)

    def test_config_json_is_read_through_upgrade(self):
        for name in python_files(tests=False):
            if name.startswith(('scripts/', 'sandbox/', 'evals/', 'desktop/')):
                continue
            with self.subTest(module=name):
                found = answers(name)['raw config']
                if name in RAW_CONFIG_READERS:
                    self.assertTrue(found, 'reads config.json through google_api.upgrade now: take it out of RAW_CONFIG_READERS')
                else:
                    self.assertEqual(found, [], f'{name}: read config.json with onboarding.load or google_api.upgrade(json.loads(...)), '
                                                'so an account from before connections named their service reads as Gmail')

    def test_raw_config_reads_are_found(self):
        source = ("import json\nimport google_api\na = json.loads(config_path.read_text())\n"
                  "b = json.loads(self.paths.config.read_text())['accounts']\nc = json.loads(path.read_text())\n"
                  "d = json.loads(Path(config_path).read_text()).get('database')\ne = google_api.upgrade(json.loads(config_path.read_text()))\n"
                  "f = json.loads((ROOT / 'config.example.json').read_text())\ng = json.loads(args.config.read_text()).get('accounts')\n")
        self.assertEqual(raw_config_reads(list(ast.walk(ast.parse(source)))), [3, 4, 9])

    def test_only_timeutil_reads_the_clock(self):
        for name in python_files(tests=False):
            if name != CLOCK_FILE and not name.startswith(CLOCK_FREE_DIRS):
                with self.subTest(module=name):
                    self.assertEqual(answers(name)['clock'], [], f'{name}: read the time with timeutil.clock() or '
                                                                   'timeutil.today(), not datetime.now() or date.today(), so tests can pin it')

    def test_the_time_to_the_second_is_timeutil_stamp(self):
        """One way to write the current time to the second, so no module keeps a now() helper of its own for it."""
        for name in python_files(tests=False):
            if name != CLOCK_FILE and not name.startswith(CLOCK_FREE_DIRS):
                with self.subTest(module=name):
                    self.assertNotRegex((ROOT / name).read_text(encoding='utf-8'), r"\bclock\(\)\.isoformat\(timespec='seconds'\)",
                                        'use timeutil.stamp()')

    def test_timeutil_is_imported_at_the_top(self):
        """A module imports timeutil once, at the top, except the ones the installer loads: timeutil reads the time
        zone when it loads, and the installer imports them before it checks the time zone (LOCAL_TIMEUTIL)."""
        for name in python_files(tests=False):
            if name.startswith(CLOCK_FREE_DIRS + ('integrations/',)):
                continue
            tree = ast.parse((ROOT / name).read_text(encoding='utf-8'))
            local = [node.lineno for node in ast.walk(tree) if node not in tree.body
                     and (isinstance(node, ast.Import) and any(alias.name == 'timeutil' for alias in node.names)
                          or isinstance(node, ast.ImportFrom) and node.module == 'timeutil')]
            with self.subTest(module=name):
                if name in LOCAL_TIMEUTIL:
                    self.assertTrue(local, 'imports timeutil at the top now: take it out of LOCAL_TIMEUTIL')
                else:
                    self.assertEqual(local, [], 'import timeutil at the top of the module')

    def test_the_clock_check_finds_direct_reads(self):
        source = ('import datetime as dt\nfrom datetime import date, datetime\nimport timeutil\n'
                  'a = dt.datetime.now(dt.timezone.utc)\nb = datetime.now()\nc = dt.date.today()\nd = date.today()\n'
                  'e = dt.datetime.utcnow()\nf = sorted(xs, key=dt.datetime.now)\ng = timeutil.clock()\n'
                  'h = timeutil.today()\ni = dt.datetime.fromisoformat(x).date()\nj = self.now()\nk = today\n')
        self.assertEqual(clock_reads(ast.walk(ast.parse(source))), [4, 5, 6, 7, 8, 9])

    def test_the_tools_that_read_the_code_see_machine(self):
        """The help chat, help_check and the string extractor read the app's code in machine/ too."""
        import tempfile
        sys.path[:0] = [str(ROOT), str(ROOT / 'scripts')]
        from machine.help import chat as help_chat
        import help_check
        import i18n_extract
        with tempfile.TemporaryDirectory() as tmp:
            folder = pathlib.Path(tmp) / 'machine' / 'sources'
            folder.mkdir(parents=True)
            (folder / 'mail.py').write_text('"""Reads the mail."""\n\ndef sync():\n    raise ValueError(\'The mailbox is not there\')\n')
            self.assertIn('machine/sources/mail.py', [s['path'] for s in help_chat.code_snippets(tmp)])
            self.assertIn('The mailbox is not there', i18n_extract.server_strings(pathlib.Path(tmp)).get('machine/sources/mail.py', []))
        self.assertIn('machine/**/*.py', help_check.TEXT_FILES)
        import inspect
        self.assertIn("glob('machine/**/*.py')", inspect.getsource(help_check.app_files))

    def test_every_name_the_string_extractor_reads_is_in_its_file(self):
        """SERVER_TEXT and CAPITALIZED name constants and functions by file: one that moves must move there too."""
        sys.path.insert(0, str(ROOT / 'scripts'))
        import i18n_extract
        for table in (i18n_extract.SERVER_TEXT, i18n_extract.CAPITALIZED):
            for path, names in table.items():
                tree = ast.parse((ROOT / path).read_text(encoding='utf-8'))
                defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
                defined |= {t.id for n in tree.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
                with self.subTest(path=path):
                    self.assertEqual([n for n in names if n not in defined], [], f'not defined in {path}: update i18n_extract')

    def test_every_i18n_area_resolves(self):
        sys.path.insert(0, str(ROOT / 'scripts'))
        import i18n_extract
        source = i18n_extract.dashboard_parts.assemble(ROOT)
        for area in i18n_extract.AREAS:
            with self.subTest(area=area):
                self.assertTrue(i18n_extract.area_strings(area, source), f'area {area} finds no strings')


def owners_report():
    creates, writes = schema_and_writes()
    tables = {}
    for table in sorted(set(creates) | set(writes)):
        tables.setdefault(owner(table, creates) or '(none)', []).append(table)
    return '\n'.join(f'{module} ({len(names)}): {", ".join(names)}' for module, names in sorted(tables.items()))


EVENT_WRITES = re.compile(r"UPDATE (?:OR \w+ )?events SET(.{0,400}?)(?:WHERE|$)", re.S)
EVENT_CONTENT = re.compile(r'\b(kind|source_id|occurred_at|title|body|metadata|deleted)\s*=')
# The only files that may name event_versions (machine/store/event_versions.py): the store, sealing, the full export's
# inventory, the portable copy's list of what it leaves out, Delete permanently's list. A new reader of earlier
# readings is added here on purpose, with its deletion and sharing rules.
EVENT_VERSIONS_NAMED = {'machine/store/event_versions.py', 'machine/store/events.py', 'machine/store/core.py', 'machine/message_seal.py',
                        'machine/export/inventory.py', 'machine/export/coverage.py', 'machine/graph/core.py',
                        'machine/routines/consequences.py',  # which calendar events changed; what they said only through events.readings, so under today's deletion and privacy rules
                        'machine/store/review.py',  # changed_lines: which lines of a long note's current reading are new, never what it said before
                        # Chat's "what changed": the owner's own app alone shows what it said before; prompts and other apps get the new text only,
                        # only for what the chat may read, and a reading that was cleared is gone here too (tests/test_answer_shown.py)
                        'machine/app/answer_shown.py',
                        'machine/export/knowledge.py'}  # the portable copy: version numbers and times of non-private sources, never their words


class EarlierReadings(unittest.TestCase):
    def sources(self):
        for path in sorted(ROOT.rglob('*')):
            rel = path.relative_to(ROOT).as_posix()
            if path.suffix in ('.py', '.ts', '.js', '.mjs') and not rel.startswith(('tests/', 'sandbox/', '.git/')) and 'node_modules/' not in rel:
                yield rel, path.read_text(errors='ignore')

    def test_no_writer_of_a_signals_content_goes_around_the_helper(self):
        """Every UPDATE of what an event says keeps the reading first (event_versions.keep, at most five lines above
        it) or says in one line why it is not a version ('# not a version: ...'). A new writer fails here."""
        bare, kept, exempt = [], 0, 0
        for rel, text in self.sources():
            for match in EVENT_WRITES.finditer(text) if rel.endswith('.py') else ():
                if not EVENT_CONTENT.search(match.group(1)):
                    continue  # bookkeeping: reviewed, set aside, moved to another account
                number = text.count('\n', 0, match.start()) + 1
                above = '\n'.join(text.split('\n')[max(0, number - 6):number])
                if 'event_versions.keep(' in above:
                    kept += 1
                elif '# not a version: ' in above:
                    exempt += 1
                else:
                    bare.append(f'{rel}:{number}')
        self.assertEqual(bare, [], 'keep the reading first (event_versions.keep) or say why it is not a version')
        self.assertEqual((kept, exempt), (2, 14))  # the sync and the owner's meeting notes keep; paragraph spacing is not a reading

    def test_only_the_store_and_the_full_export_name_the_table(self):
        # search, the similarity index, prompts and sharing read `events` only; the portable copy for another AI reads
        # when earlier readings were replaced, never what they said
        self.assertEqual({rel for rel, text in self.sources() if 'event_versions' in text}, EVENT_VERSIONS_NAMED)


class DecisionRows(unittest.TestCase):
    """Every row of `decisions` says who decided and where (machine/store/decision_rows.py): one function writes them,
    and it cannot be called without `who`. A new writer calls decision_rows.write(db, ..., who=...)."""

    def test_only_one_module_inserts_a_decision(self):
        insert = re.compile(r'(?:INSERT|REPLACE)(?:\s+OR\s+\w+)?\s+INTO\s+(?:main\.)?["`\[]?decisions\b', re.I)
        found = sorted(path for path in python_files(tests=False) if any(insert.search(text) for _line, text in answers(path)['strings']))
        self.assertEqual(found, ['machine/store/decision_rows.py'], 'write a decision with decision_rows.write(db, ..., who=...): it says who decided and where')

    def test_every_call_says_who(self):
        missing = []
        for path in python_files(tests=False):
            for node in ast.walk(ast.parse((ROOT / path).read_text(encoding='utf-8'))):
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'write'
                        and getattr(node.func.value, 'id', None) == 'decision_rows' and 'who' not in {k.arg for k in node.keywords}):
                    missing.append(f'{path}:{node.lineno}')
        self.assertEqual(missing, [], 'decision_rows.write needs who=(actor, surface), or BY_RULE, BY_MODEL, BY_MACHINE or AS_NAMED')
        write = next(n for n in ast.parse((ROOT / 'machine/store/decision_rows.py').read_text(encoding='utf-8')).body
                     if isinstance(n, ast.FunctionDef) and n.name == 'write')
        required = [a.arg for a, default in zip(write.args.kwonlyargs, write.args.kw_defaults) if default is None]
        self.assertEqual(required, ['who'], 'who has no default: leaving it out is an error, not an unknown row')


# A replace, update or delete of a row in a table whose old values are kept (change_log.TABLES)
CHANGE_WRITES = re.compile(r'\b(?:(?:INSERT\s+OR\s+REPLACE|REPLACE)\s+INTO|UPDATE(?:\s+OR\s+\w+)?|DELETE\s+FROM)\s+(\w+)'
                           r'|\bINSERT\s+INTO\s+(\w+)\b.*\bON\s+CONFLICT\b.*\bDO\s+UPDATE\b', re.I | re.S)


def _writes_kept(sql, match):
    """The write `match` (CHANGE_WRITES) is about: a row of a TABLES table, or a kept column of a COLUMNS one (an update
    that sets it, or a whole-row replace; a SET built in code counts too)."""
    from machine import change_log
    table = match.group(1) or match.group(2)
    if table in change_log.TABLES:
        return True
    if table not in change_log.COLUMNS or re.match(r'DELETE', match.group(0), re.I):
        return False
    if re.match(r'(INSERT\s+OR\s+REPLACE|REPLACE)\b', match.group(0), re.I):
        return True
    sets = re.split(r'\bSET\b', sql, maxsplit=1, flags=re.I)[1] if re.search(r'\bSET\b', sql, re.I) else ''
    sets = re.split(r'\bWHERE\b', sets, maxsplit=1, flags=re.I)[0]
    return '{}' in sets or any(re.search(rf'\b{c}\s*=', sets) for c in change_log.COLUMNS[table][1])


class ChangesKept(unittest.TestCase):
    """Log before overwrite (machine/change_log.py): every function that replaces, updates or deletes a row of a table in
    change_log.TABLES, or updates a kept column of one in change_log.COLUMNS, also calls change_log (keep, replace,
    change, forget...), or says in one line why it is not a change (`# not a change: ...` on the statement's line or
    just above it). A new writer fails here."""
    # Writers whose own step comes later: (file, function). Empty now; it only gets shorter, so nothing is added here.
    LATER = set()

    def test_no_writer_replaces_a_kept_value_without_keeping_it(self):
        from machine import change_log
        bare, kept, exempt, later = [], 0, 0, set()
        for path in python_files(tests=False):
            if path == 'machine/change_log.py':
                continue
            text = (ROOT / path).read_text(encoding='utf-8')
            if not any(t in text for t in (*change_log.TABLES, *change_log.COLUMNS)):
                continue
            lines = text.split('\n')
            tree = ast.parse(text, path)
            functions = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
            # a statement at the top of the module (a table of fixed statements) says it once, above itself
            top = {i: n.lineno for n in tree.body if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
                   for i in range(n.lineno, (n.end_lineno or n.lineno) + 1)}
            for line, sql in answers(path)['strings']:
                match = CHANGE_WRITES.search(sql)
                if not match or not _writes_kept(sql, match):
                    continue
                inside = [f for f in functions if f.lineno <= line <= f.end_lineno]
                function = min(inside, key=lambda f: f.end_lineno - f.lineno) if inside else None
                if function and any(isinstance(n, ast.Attribute) and getattr(n.value, 'id', None) == 'change_log' for n in ast.walk(function)):
                    kept += 1
                elif any('# not a change: ' in lines[i] for i in range(max(0, min(line, top.get(line, line)) - 4), min(len(lines), line + 1))):
                    exempt += 1
                elif function and (path, function.name) in self.LATER:
                    later.add((path, function.name))
                else:
                    bare.append(f'{path}:{line} {function.name if function else ""}')
        self.assertEqual(bare, [], 'keep the old value first (change_log.replace, keep or change) or say why it is not a change')
        self.assertEqual(self.LATER - later, set(), 'kept now, or gone: take it out of LATER')
        self.assertGreaterEqual(kept, 44)  # the Graph's writers, seen
        # the import's Undo statements (4), a summary's dismissed suggestion and Delete permanently (2), the sandbox's
        # skills (1), a deletion of details and their table given up (3), the day of a job move (1), and look-ups that were another company's, hold nothing or
        # only lose a link or a date (6), the statements an Undo of a merge writes with, kept where they are used (5); a new exemption is counted here on purpose
        self.assertEqual(exempt, 22)

    def test_which_writes_count(self):
        """A COLUMNS table counts for its kept columns only: a promise's check time or status alone is bookkeeping."""
        for sql, counts in (('UPDATE promises SET due=?,check_at=? WHERE id=?', True), ('UPDATE promises SET check_at=? WHERE id=?', False),
                            ("UPDATE promises SET status='kept',note=? WHERE id=?", True), ('DELETE FROM promises WHERE id=?', False),
                            ('UPDATE project_success SET {} WHERE project_id=?', True), ('UPDATE suggestions SET done_when=? WHERE id=?', True),
                            ('UPDATE suggestions SET done_when_by=? WHERE id=?', False), ('DELETE FROM voices WHERE channel=?', True)):
            self.assertEqual(_writes_kept(sql, CHANGE_WRITES.search(sql)), counts, sql)

    def test_the_writes_it_looks_for(self):
        for sql in ('INSERT OR REPLACE INTO person_roles(identifier) VALUES(?)', 'REPLACE INTO graph_names VALUES(?)',
                    'UPDATE person_orgs SET org=?', 'DELETE FROM org_edits WHERE domain=?',
                    'INSERT INTO person_facts(identifier) VALUES(?) ON CONFLICT(identifier,field) DO UPDATE SET value=excluded.value'):
            match = CHANGE_WRITES.search(sql)
            self.assertTrue(match and (match.group(1) or match.group(2)), sql)
        for sql in ('INSERT INTO person_facts(identifier) VALUES(?)', 'SELECT role FROM person_roles', 'INSERT OR IGNORE INTO graph_names VALUES(?)'):
            match = CHANGE_WRITES.search(sql)
            self.assertFalse(match and (match.group(1) or match.group(2)), sql)


class ProposalLog(unittest.TestCase):
    """The proposal log (machine/store/proposals.py): old versions of a to-do reach no search, no sharing and no
    connected AI, because nothing names its tables but its own module and the lists that register them."""
    REGISTERS = {'machine/store/proposals.py', 'machine/message_seal.py', 'machine/export/inventory.py', 'machine/export/coverage.py', 'machine/store/views.py',
                 'machine/graph/core.py', 'evals/regeneration/allowlist.py'}  # machine/graph/core.py: Delete permanently's list of tables to delete from by message;
    # evals/regeneration/allowlist.py: the R0b eval's list of what each part may read (arm C, sealed in its run folder)
    # Files that overwrite a to-do's title, text or next action with no hook of their own. Their writes are still
    # logged, before the next overwrite, decision, approval or showing (proposals.keep), without who and when. This
    # list only gets shorter: new code calls proposals.note after its write.
    NO_HOOK = {'machine/people/follow_ups.py', 'machine/graph/core.py', 'machine/app/action_runs.py', 'machine/main.py', 'machine/store/machine_cards.py', 'machine/store/outcomes.py',
               'machine/store/promises.py', 'machine/app/skills.py'}
    SKIP = {'.git', 'node_modules', 'tests', 'docs', '__pycache__', 'sandbox'}

    def sources(self, suffixes):
        for path in ROOT.rglob('*'):
            if path.suffix in suffixes and path.is_file() and not self.SKIP & set(path.relative_to(ROOT).parts):
                yield path.relative_to(ROOT).as_posix(), path.read_text(encoding='utf-8', errors='replace')

    def test_only_the_log_reads_its_tables(self):
        named = {name for name, text in self.sources({'.py', '.js', '.mjs', '.ts', '.html', '.sh'}) if re.search('proposal_revisions|proposal_evidence', text)}
        self.assertEqual(named - self.REGISTERS, set(), 'the proposal log is read only through machine/store/proposals.py')
        users = {name for name, text in self.sources({'.py'}) if re.search(r'proposals\.history\(|proposals\.resting_on\(|talk_live\.showings\(', text)}
        # experience_records.py: the knowledge export's proposals.jsonl (schema 2), private evidence left out; and its
        # privacy-safe history() and resting_on() for any other reader (today's rules applied, withheld words never returned):
        # the experience reader and a connected AI's get_todo history and why_not (machine/ai/experience.py) use those
        self.assertEqual(users - {'machine/store/proposals.py', 'machine/export/experience_records.py'}, set(),
                         'history() feeds no prompt, search or share yet: say in the pull request what reads it and why')

    def test_writers_with_no_hook_only_get_fewer(self):
        writes = re.compile(r"UPDATE suggestions SET[^'\"]*\b(title|body|next_action)=")
        found = {name for name, text in self.sources({'.py'}) if writes.search(text) and 'proposals.' not in text}
        self.assertEqual(found - self.NO_HOOK, set(), 'this code overwrites a to-do\'s words: call proposals.note(db, id, made_by) after the write')
        self.assertEqual(self.NO_HOOK - found, set(), 'hooked or gone: take it out of NO_HOOK')


def _sql(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        return ''.join(v.value if isinstance(v, ast.Constant) else '{}' for v in node.values)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return _sql(node.left) + _sql(node.right)
    return ''


def _scrubbed_writes(sql):
    """The scrubbed columns (journal_scrub.STORES) this SQL writes values into: {(table, column)}."""
    from machine import journal_scrub
    sql, out = ' '.join(sql.split()), set()
    for store, columns in journal_scrub.STORES.items():
        if not columns:
            continue
        table = store.split('.')[0]
        insert = re.search(rf'\bINTO\s+{table}\s*\(([^)]*)\)', sql, re.I)
        if insert:
            out |= {(table, c) for c in columns if c in {x.strip() for x in insert.group(1).split(',')}}
        elif re.search(rf'\bINTO\s+{table}\b', sql, re.I):
            out |= {(table, c) for c in columns}  # every column, unnamed
        update = re.search(rf'\bUPDATE\s+{table}\s+SET\s+(.*?)(?:\bWHERE\b|$)', sql, re.I)
        if update:
            for part in update.group(1).split(','):
                name, _, value = part.partition('=')
                if name.strip() in columns and value.strip().upper() != 'NULL':
                    out.add((table, name.strip()))
    return out


def unscrubbed(source, name='<source>'):
    """[(line, what)] of SQL writes into a scrubbed column whose values don't pass through journal_scrub."""
    problems = []
    for node in ast.walk(ast.parse(source, name)):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in ('execute', 'executemany')
                and node.args):
            continue
        written = _scrubbed_writes(_sql(node.args[0]))
        if written and not any('journal_scrub.' in ast.unparse(a) for a in node.args[1:]):
            problems.append((node.lineno, ', '.join(sorted(f'{t}.{c}' for t, c in written))))
    return problems


class JournalScrub(unittest.TestCase):
    """Every write to the text of a store kept for good (experience.STORES) goes through machine/journal_scrub.py."""
    SKIP = {'tests', 'evals', 'node_modules', '.git', '.venv', '__pycache__'}

    def test_every_kept_store_is_covered(self):
        from machine.runs import experience
        from machine import journal_scrub
        self.assertEqual(sorted(journal_scrub.STORES), sorted(experience.STORES), 'say in journal_scrub.STORES how a new kept store is scrubbed')

    def test_every_writer_scrubs(self):
        from machine import journal_scrub
        tables = sorted({store.split('.')[0] for store, columns in journal_scrub.STORES.items() if columns})
        self.assertTrue({'preparation_calls', 'profile_runs', 'run_turns'} <= set(tables))
        problems = []
        for path in sorted(ROOT.rglob('*.py')):
            parts = path.relative_to(ROOT).parts
            if self.SKIP & set(parts) or path.name == 'machine/journal_scrub.py':
                continue
            source = path.read_text(encoding='utf-8')
            if any(table in source for table in tables):
                problems += [f'{path.relative_to(ROOT)}:{line} writes {what} without journal_scrub' for line, what in unscrubbed(source, str(path))]
        self.assertEqual(problems, [])
        for path in [*ROOT.glob('*.mjs'), *ROOT.glob('helpers/*.mjs'), *ROOT.glob('openclaw-plugin/*.ts'), *ROOT.glob('*.js')]:  # only the service writes them
            self.assertIsNone(re.search(rf'\b(?:INTO|UPDATE)\s+(?:{"|".join(tables)})\b', path.read_text(encoding='utf-8'), re.I), path.name)

    def test_the_check_catches_a_new_writer(self):
        bad = ("db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)', (j, c, t, json.dumps(p), s))\n"
               "db.execute('UPDATE profile_runs SET evidence=? WHERE run_id=?', (json.dumps(e), r))\n"
               "db.execute(f'UPDATE preparation_calls SET result=?,error=? WHERE job_id=?', (json.dumps(r), e, j))\n"
               "db.execute('INSERT INTO run_turns(run_id,n,role,text,at,ref) VALUES(?,?,?,?,?,?)', (r, n, o, t, a, f))\n")
        good = ("db.execute('UPDATE profile_runs SET evidence=NULL WHERE rowid=?', (r,))\n"
                "db.execute('INSERT INTO profile_runs(run_id,status,kind) VALUES(?,?,?)', (r, s, k))\n"
                "db.execute('UPDATE profile_runs SET evidence=? WHERE run_id=?', (journal_scrub.dumps(db, e), r))\n"
                "db.execute('INSERT INTO run_turns(run_id,n,role,text,at,ref) VALUES(?,?,?,?,?,?)', (r, n, o, journal_scrub.kept(db, t), a, f))\n"
                "db.execute(\"UPDATE run_turns SET text=NULL,gap='redacted' WHERE id=?\", (i,))\n")
        self.assertEqual([line for line, _ in unscrubbed(bad)], [1, 2, 3, 4])
        self.assertEqual(unscrubbed(good), [])


# Every place that makes a one-shot model turn on OpenClaw, and so goes through model_service.run (tests/
# test_model_service.py tests the helper itself). A new place adds itself here; one that starts the CLI fails below.
MODEL_RUN_SITES = {
    'machine/app/admin.py': 1, 'machine/app/birthdays.py': 1, 'machine/app/bring_in.py': 2, 'machine/todos/bug_gate.py': 1, 'machine/app/discoveries.py': 1, 'machine/app/goals.py': 1, 'machine/app/history_notes.py': 1, 'machine/learning/kept_lessons.py': 1,
    'machine/app/learned_skills.py': 1,
    'machine/app/inbox_cleanup.py': 1, 'machine/app/mail_cleanup.py': 2, 'machine/app/memory_import.py': 1, 'machine/learning/missed_work.py': 1, 'machine/app/reading_digest.py': 1,
    'machine/app/recurring.py': 1, 'machine/app/reorder.py': 1, 'machine/app/routine_chat.py': 1, 'machine/app/routines.py': 1, 'machine/app/secondhand.py': 1, 'machine/app/stay_in_touch.py': 1, 'machine/app/subscriptions.py': 1,
    'machine/experiments/turns.py': 1, 'machine/knowledge/page_making.py': 1, 'machine/routines/finding_gate.py': 2,
    'machine/app/ai_drafts.py': 1, 'machine/app/batch_review.py': 1, 'machine/app/bot.py': 2, 'machine/app/done_elsewhere.py': 1, 'machine/app/family_questions.py': 1,
    'machine/app/first_pass.py': 1, 'machine/app/graph_actions.py': 3, 'machine/app/one_turn.py': 1,
    'machine/app/private_matters.py': 1,
    'machine/app/draft_first.py': 1, 'machine/app/draft_language.py': 1, 'machine/app/handled_check.py': 1, 'machine/app/meeting_prep.py': 1, 'machine/app/meeting_writes.py': 1, 'machine/app/morning_story.py': 1, 'machine/app/message_reply.py': 1,
    'machine/app/promise_checks.py': 3, 'machine/app/promise_look.py': 1, 'machine/app/result_checks.py': 1, 'machine/app/same_ask.py': 1, 'machine/app/same_item.py': 1, 'machine/app/search_ask.py': 2, 'machine/app/settled.py': 1, 'machine/app/plan_look.py': 1,
    'machine/app/summaries.py': 4, 'machine/app/trips.py': 1, 'machine/app/words_only.py': 1, 'machine/app/lasting.py': 1, 'machine/app/workers.py': 1, 'machine/app/school_days.py': 1,
    'machine/app/shop_todos.py': 1, 'machine/app/small_ask.py': 1, 'machine/app/talk_steps.py': 1, 'model_fallback.py': 1,
}
# The only places that may still start `openclaw infer model run` themselves, and why
MODEL_RUN_CLI = {
    'machine/help/chat.py': 'openclaw_model_run: the CLI path itself, model_service.run falls back to it',
    'model_fallback.py': 'the model and fallback checks read the provider error and attempts the CLI prints',
    'machine/learning/missed_work.py': 'a stand-in run (tests) keeps the CLI call it always made',
}
INFER_MODEL = re.compile(r'\binfer\s+model\b')


def cli_path_uses(source):
    """Lines that reach help_chat.openclaw_model_run: an attribute, an import (also renamed), a bare name, or the
    name as a string (getattr)."""
    lines = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Attribute) and node.attr == 'openclaw_model_run' \
                or isinstance(node, ast.Name) and node.id == 'openclaw_model_run' \
                or isinstance(node, ast.alias) and node.name == 'openclaw_model_run' \
                or isinstance(node, ast.Constant) and node.value == 'openclaw_model_run':
            lines.append(getattr(node, 'lineno', 0))
    return lines


def cli_starts(source):
    """Lines that start `infer model` in Python: the words next to each other in a list, tuple or set of strings, or
    in one string (a shell command, an f-string) that isn't a docstring."""
    tree = ast.parse(source)
    docs = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body \
                and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant):
            docs.add(id(node.body[0].value))
    lines = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
            words = [e.value.strip() if isinstance(e, ast.Constant) and isinstance(e.value, str) else None for e in node.elts]
            if any(words[i:i + 2] == ['infer', 'model'] for i in range(len(words))):
                lines.append(node.lineno)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs and INFER_MODEL.search(node.value):
            lines.append(node.lineno)
        elif isinstance(node, ast.JoinedStr):
            text = ''.join(v.value if isinstance(v, ast.Constant) else ' x ' for v in node.values)
            if INFER_MODEL.search(text):
                lines.append(node.lineno)
    return sorted(set(lines))


def js_cli_starts(text):
    """Lines that start `infer model` in JavaScript: the two words as strings next to each other, or inside one string
    or template, outside comments."""
    code = re.sub(r'//[^\n]*|/\*.*?\*/', lambda m: re.sub(r'[^\n]', ' ', m[0]), text, flags=re.S)
    found = [m.start() for m in re.finditer(r"""['"`]infer['"`]\s*,\s*['"`]model['"`]""", code)]
    found += [m.start() for m in re.finditer(r"""(['"`])(?:(?!\1)[^\\\n]|\\.)*\binfer\s+model\b(?:(?!\1)[^\\\n]|\\.)*\1""", code)]
    return sorted({code.count('\n', 0, start) + 1 for start in found})


def code_files(*suffixes):
    """The app's own code: no tests, dependencies, docs or build output."""
    skip = {'tests', 'node_modules', 'docs', '.git', 'dist', 'build', 'scripts', 'site'}
    for suffix in suffixes:
        for path in ROOT.rglob('*' + suffix):
            if not skip.intersection(path.relative_to(ROOT).parts[:-1]):
                yield path


class OneShotModelTurns(unittest.TestCase):
    """Every one-shot model turn on OpenClaw goes through model_service.run (one kept-alive helper, the CLI only as its
    fallback), never a new `openclaw infer model run` process of its own."""

    def test_every_one_shot_place_goes_through_the_helper(self):
        """The inventory: each place calls model_service.run as often as it makes a turn."""
        found = {}
        for path in code_files('.py'):
            n = path.read_text(encoding='utf-8').count('model_service.run(')
            if n and path.name != 'model_service.py':
                found[path.relative_to(ROOT).as_posix()] = n
        self.assertEqual(found, MODEL_RUN_SITES)

    def test_every_one_shot_says_what_it_is_for(self):
        """A fixed word, never one made at run time: the service log counts tokens by it (model_service.run)."""
        unnamed = []
        for rel in MODEL_RUN_SITES:
            for node in ast.walk(ast.parse((ROOT / rel).read_text(encoding='utf-8'))):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'run' \
                        and getattr(node.func.value, 'id', '') == 'model_service':
                    word = next((k.value for k in node.keywords if k.arg == 'purpose'), None)
                    if not isinstance(word, ast.Constant) or not re.fullmatch(r'[a-z_]{3,30}', str(word.value)):
                        unnamed.append(f'{rel}:{node.lineno}')
        self.assertEqual(unnamed, [], "give the call purpose='a_fixed_word'")

    def test_no_place_starts_the_cli_itself(self):
        """A new one-shot turn that reaches help_chat.openclaw_model_run (called, imported or looked up by name), or
        starts `openclaw infer model` in any form (Python or JavaScript), fails here."""
        direct, starts = [], []
        for path in code_files('.py'):
            rel, source = path.relative_to(ROOT).as_posix(), path.read_text(encoding='utf-8')
            direct += [f'{rel}:{line}' for line in cli_path_uses(source) if rel not in ('machine/help/chat.py', 'model_service.py')]
            starts += [f'{rel}:{line}' for line in cli_starts(source) if rel not in MODEL_RUN_CLI]
        for path in code_files('.mjs', '.ts', '.js'):
            rel = path.relative_to(ROOT).as_posix()
            starts += [f'{rel}:{line}' for line in js_cli_starts(path.read_text(encoding='utf-8'))]
        self.assertEqual(direct, [], 'call model_service.run instead of help_chat.openclaw_model_run')
        self.assertEqual(starts, [], 'a one-shot turn goes through model_service.run, not its own `infer model run`')
        for rel in MODEL_RUN_CLI:
            self.assertTrue(cli_starts((ROOT / rel).read_text(encoding='utf-8')), rel)  # the list stays true

    def test_the_check_catches_every_form(self):
        """The forms a new place could take, each caught; the docstrings and comments that only name the CLI are not."""
        for source in ("from machine.help.chat import openclaw_model_run\nopenclaw_model_run(config, text)\n",
                       "from machine.help.chat import openclaw_model_run as ask\n",
                       "import help_chat\nrun = getattr(help_chat, 'openclaw_model_run')\n",
                       "help_chat.openclaw_model_run(config, text)\n"):
            with self.subTest(source):
                self.assertTrue(cli_path_uses(source))
        for source in ("subprocess.run(['openclaw', 'infer', 'model', 'run', '--prompt', p])\n",
                       "subprocess.run(('openclaw', 'infer', 'model', 'run', '--gateway'))\n",
                       "args = [bin, 'infer', 'model', 'run']\n",
                       "subprocess.run(f'{bin} infer model run --prompt {p}', shell=True)\n",
                       "subprocess.run('openclaw infer model run --gateway --json', shell=True)\n",
                       "os.system('openclaw  infer   model run')\n",
                       "cmd = ['openclaw', 'infer', 'model']\ncmd += ['run']\n",
                       "subprocess.run(['openclaw', 'infer', 'model', 'run'] + extra)\n"):
            with self.subTest(source):
                self.assertTrue(cli_starts(source))
        for source in ('def f():\n    """It used to start `openclaw infer model run` per turn."""\n',
                       '# openclaw infer model run\nx = 1\n', "args = ['infer', 'image', 'describe']\n"):
            with self.subTest(source):
                self.assertEqual(cli_starts(source), [])
        for source in ("spawn(bin, ['infer', 'model', 'run'])", 'spawn(bin, ["infer","model"])', "execSync(`${bin} infer model run`)",
                       "exec('openclaw infer model run --gateway')"):
            with self.subTest(source):
                self.assertTrue(js_cli_starts(source))
        self.assertEqual(js_cli_starts("// one `openclaw infer model run` per turn\nconst x = 1;"), [])


# --- `openclaw` commands go through machine/openclaw_cli.py (tests/test_openclaw_cli.py has the gate itself) ---

OPENCLAW_SKIP = {'tests', 'node_modules', 'docs', '.git', 'dist', 'build', 'scripts', 'site'}
SPAWN = re.compile(r'\bsubprocess\.(?:run|Popen|check_output|check_call|call)\b')
# an argv list whose first item is the openclaw binary, in the forms the app writes it
OPENCLAW_ARGV = re.compile(r"""\[\s*(?:str\([^\[\]]*?get\(\s*['"]openclaw['"]\s*\)[^\[\]]*?\)|['"]openclaw['"]|openclaw|binary"""
                           r"""|self\.binary|self\.openclaw\(\)|command)\s*,""")
# Places that start a process with such an argv directly, and why that is right for them
OPENCLAW_DIRECT = {
    'machine/backup/core.py:run': 'restic (self.binary), not openclaw',
    'browser_viewer.py:install': 'a setup step run from the command line, not by the running app',
    'integrations/linkedin_inbox.py:oc': 'a reader run as a program of its own; it cannot import the app',
    'integrations/x_inbox.py:oc': 'a reader run as a program of its own; it cannot import the app',
    'machine/engine/tools/search.py:_provider': "holds an openclaw_cli.slot and starts through child_oom; its own Popen, so that the run's Stop ends it",
}


def direct_starts(source, rel):
    """'path:function' for each function that builds an openclaw argv and starts it with subprocess itself (in its body
    or as a parameter's default), docstrings and comments left out."""
    found = []
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        text = ast.get_source_segment(source, node) or ''
        for inner in ast.walk(node):
            if inner is not node and isinstance(inner, (ast.FunctionDef, ast.AsyncFunctionDef)):
                text = text.replace(ast.get_source_segment(source, inner) or '', '')  # looked at on its own
        text = re.sub(r'#[^\n]*', '', re.sub(r'(?s)(\'\'\'|""").*?\1', '', text))
        if SPAWN.search(text) and OPENCLAW_ARGV.search(text):
            found.append(f'{rel}:{node.name}')
    return found


OPENCLAW_GATES = ('openclaw_cli.run', 'openclaw_cli.try_run', 'openclaw_cli.run_any')


def run_defaults(node):
    """{parameter: its default, as written} of one function."""
    args = node.args
    positional = args.posonlyargs + args.args
    out = {a.arg: ast.unparse(d) for a, d in zip(positional[len(positional) - len(args.defaults):], args.defaults)}
    out.update((a.arg, ast.unparse(d)) for a, d in zip(args.kwonlyargs, args.kw_defaults) if d is not None)
    return out


def gated_names(trees):
    """The names of the functions (and of classes whose __init__ is one) that take a run defaulting to a gate."""
    names = set()
    for tree in trees:
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and set(run_defaults(node).values()) & set(OPENCLAW_GATES):
                names.add(node.name)
            if isinstance(node, ast.ClassDef):
                init = next((n for n in node.body if isinstance(n, ast.FunctionDef) and n.name == '__init__'), None)
                if init and set(run_defaults(init).values()) & set(OPENCLAW_GATES):
                    names.add(node.name)
    return names


def plain_hand_ons(tree, rel, gated):
    """'path:function' for each function whose own parameter defaults to subprocess.run and goes on to a gated one:
    called without that argument, the gated callee's `openclaw` command would bypass the gate (2026-11-30 review)."""
    found = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        plain = {name for name, default in run_defaults(node).items() if default == 'subprocess.run'}
        for call in ast.walk(node) if plain else ():
            func = getattr(call, 'func', None)
            name = func.attr if isinstance(func, ast.Attribute) else func.id if isinstance(func, ast.Name) else None
            values = [*call.args, *(k.value for k in call.keywords)] if isinstance(call, ast.Call) else []
            if name in gated and any(isinstance(v, ast.Name) and v.id in plain for v in values):
                found.append(f'{rel}:{node.name}')
                break
    return found


def app_sources():
    for path in sorted(ROOT.rglob('*.py')):
        rel = path.relative_to(ROOT)
        if not OPENCLAW_SKIP.intersection(rel.parts[:-1]):
            yield rel.as_posix(), path.read_text(encoding='utf-8')


class OpenclawCommands(unittest.TestCase):
    """The places the app starts an `openclaw` command use openclaw_cli (its run as their default, or run/run_any)."""

    def test_no_place_starts_openclaw_itself(self):
        found = []
        for path in sorted(ROOT.rglob('*.py')):
            rel = path.relative_to(ROOT)
            if not OPENCLAW_SKIP.intersection(rel.parts[:-1]):
                found += direct_starts(path.read_text(encoding='utf-8'), rel.as_posix())
        self.assertEqual(sorted(set(found) - set(OPENCLAW_DIRECT)), [], 'start `openclaw` commands with machine.openclaw_cli.run')
        self.assertEqual(sorted(set(OPENCLAW_DIRECT) - set(found)), [])  # the list stays true

    def test_graph_children_start_inside_the_background_slot(self):
        def launches(tree):
            return {n for n in tree if isinstance(n, ast.Call) and ast.unparse(n.func) == 'subprocess.Popen'}

        for name in ('machine/apart.py',):  # the children of the Graph, the Shared Graph and the steps start there
            with self.subTest(name):
                starts = launches(nodes(name))
                gated = {call for n in nodes(name) if isinstance(n, ast.With)
                         if any(ast.unparse(item.context_expr) == 'openclaw_cli.slot(wait=False)' for item in n.items)
                         for stmt in n.body for call in launches(ast.walk(stmt))}
                self.assertTrue(starts, 'expected a graph child')
                self.assertEqual(starts - gated, set(), 'graph children must share the OpenClaw slot')

    def test_the_check_catches_every_form(self):
        for body in ("    return subprocess.run([str(config.get('openclaw') or 'openclaw'), 'models', 'status'], timeout=9)\n",
                     "    subprocess.run(['openclaw', 'browser', '--json'])\n",
                     "    subprocess.Popen([openclaw, 'logs'])\n",
                     "    self.run([self.binary, *args])\n",):
            source = 'def f(config, run=subprocess.run):\n' + body if 'self.run' in body else 'def f(config):\n' + body
            with self.subTest(body):
                self.assertEqual(direct_starts(source, 'x.py'), ['x.py:f'])
        for source in ("def f(config, run=openclaw_cli.run):\n    return run(['openclaw', 'models', 'status'], timeout=9)\n",
                       "def f():\n    subprocess.run(['systemctl', '--user', 'show'])\n",
                       'def f():\n    """It used to run subprocess.run([\'openclaw\', \'x\'])."""\n'):
            with self.subTest(source):
                self.assertEqual(direct_starts(source, 'x.py'), [])

    def test_no_place_hands_plain_subprocess_run_to_a_gated_one(self):
        """A caller whose own run defaults to subprocess.run and passes it on: the worker calls it with no arguments, so
        the callee's `openclaw` command never waits (WhatsApp photos and voice notes, 180 s commands, until 2026-11-30)."""
        sources = list(app_sources())
        # one tree at a time (all of them take a gigabyte), and only of files that name the module a default comes from
        gated = gated_names(ast.parse(text) for _, text in sources if 'openclaw_cli' in text)
        found = [hit for rel, text in sources if 'subprocess' in text for hit in plain_hand_ons(ast.parse(text), rel, gated)]
        self.assertEqual(found, [], 'default run to machine.openclaw_cli.run (owner waits) or try_run (background)')
        old = ('def whatsapp_photo_step(self, run=subprocess.run):\n    return self.whatsapp_photo_read(row, run)\n'
               'def whatsapp_voice_ready(self, run=subprocess.run):\n    return whatsapp_voice.ready(self.config, run)\n'
               "def fine(self, run=subprocess.run):\n    return run(['systemctl'])\n")
        self.assertEqual(plain_hand_ons(ast.parse(old), 'x.py', gated), ['x.py:whatsapp_photo_step', 'x.py:whatsapp_voice_ready'])


if __name__ == '__main__':
    if sys.argv[1:] == ['--owners']:
        print(owners_report())
    elif sys.argv[1:] == ['--layers']:
        for layer in sorted(set(MACHINE_LAYERS.values())):
            print(layer, ' '.join(sorted(area for area, at in MACHINE_LAYERS.items() if at == layer)))
    else:
        unittest.main()
