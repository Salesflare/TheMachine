#!/usr/bin/env python3
"""Check the help articles in docs/help/ against the code, so they stay true as the app changes.

Each article is Markdown with a small front-matter block:

    ---
    title: Gmail
    area: connections
    summary: One line for the article list and search.
    covers: connector:gmail
    code: onboarding.py, machine/sources/google_api.py
    site: Connect Google
    ---

It fails when:
- a feature exists without an article: every connector (onboarding.SERVICES and connectors/*.py), every dashboard tab
  (the sidebar's data-tab buttons), every Settings tab (SETTINGS_TABS) and every entry of FEATURES below must be in
  some article's `covers`, unless PENDING says why not yet;
- an article covers a feature that no longer exists, or names a `code` path that is gone, or the dashboard's Help link
  (HELP_FOR and GRAPH_HELP in dashboard.html) points at an article that doesn't exist;
- an article names app text that no longer exists: every **bold** phrase is button or label text and must be text
  the app can show (its string literals and markup, not a comment or docstring; label_text()); a `/route` in backticks must appear in the code; `assistant <command>` must be a CLI command.
  Text the hosted control plane shows (its setup and account pages) goes in `site:`, and its own test checks it
  (also that the article uses each one: the site's daily help sync stops on one it doesn't);
- the copy breaks the house style: an em dash, a line that starts with "You", a paragraph over 420 characters,
  a word the site never shows (discount, proration, incl. VAT),
  a summary over 160, a placeholder other than TOKENS (like {price.standard}, which the site fills in), or Markdown
  the site does not render (only ## and ### headings, paragraphs, - and 1. lists,
  **bold**, `code` and links; a link to another article is its file name, like gmail.md, and a #part must be a heading it has);
- a current translation (docs/help/<language>/<article>.md, shown in the dashboard's Help in that language, made
  from this English, with its headings, paragraphs, list items, link targets and code; the headings' anchors are
  the English ones, by position) doesn't match its English article: other front matter than title, summary and translated, a link to an
  article that doesn't exist; or any translation has an em dash;
- any article's front matter, English or translated, has a line ending in a space (write "covers:", not "covers: "):
  the site copies these files byte for byte and its whitespace check refuses them. Pull requests change the English only: an article
  not translated yet, translated from older English or out of step with it, is the daily translator's
  (scripts/translate.py); Help shows the English one for an article not translated yet.

    python3 scripts/help_check.py          # prints what is wrong, exit code 1 if anything is
    git diff --name-only main | python3 scripts/help_check.py --changed
        # a warning for each article whose code: files changed without it (CI shows it on pull requests; exit 0)
    python3 scripts/help_check.py --stamps BASE
        # fails on a translation whose translated: stamp changed since BASE while its body did not (CI, pull requests
        # not from the translator bot): the stamp says which English the body was made from, so only a new body moves it
"""
import subprocess
import ast
import functools
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import dashboard_parts  # noqa: E402  (the dashboard's source, assembled from its parts)

HELP = ROOT / 'docs' / 'help'
# The areas of the help, in the order the site shows them.
AREAS = {'getting-started': 'Getting started', 'cards': 'To-dos and chat', 'calendar': 'Calendar', 'graph': 'Graph',
         'connections': 'Connections', 'fleet': 'Fleet and The Machine Network', 'weekly': 'Weekly recap',
         'settings': 'Settings', 'account': 'Account and billing', 'security': 'Security and privacy',
         'troubleshooting': 'Troubleshooting'}
# Features that are not a connector, tab or Settings tab, each with a piece of code that shows it still exists.
# Add one when you add such a feature; when its code is gone, the check asks you to update or delete its article.
FEATURES = {
    'learning:skills': ('dashboard.html', "['skills','Skills']"),  # Learning's Skills tab (Settings, Skills until 2026-12)
    'do-it': ('dashboard.html', 'Do it'),
    'history': ('machine/app/history.py', 'def history_step'),
    'snooze': ('dashboard.html', 'id="snooze-dialog"'),
    'send-later': ('dashboard.html', 'id="send-later"'),
    'card-chat': ('dashboard.html', 'id="chat'),
    'main-chat': ('dashboard.html', "id:'main-chat'"),
    'hand-to-agent': ('dashboard.html', 'Hand to Codex'),
    'promises': ('dashboard.html', 'You promised'),
    'telegram': ('machine/delivery/telegram.py', 'telegram_owner'),
    'chatgpt': ('docs/models.md', 'ChatGPT'),
    'mistral': ('dashboard/settings-notify.js', "m.provider==='mistral'"),
    'phone-app': ('manifest.webmanifest', '"name"'),
    'mobile-app': ('machine/notify.py', 'def app_push'),
    'weekly-recap': ('machine/app/recap_week.py', 'def compose'),
    'milestones': ('machine/store/done_milestones.py', 'LEVELS'),
    'enrichment': ('machine/sources/enrichment.py', 'def '),
    'network': ('machine/fleet/network.py', 'def '),
    'friends': ('machine/fleet/friends.py', 'def '),
    'family': ('machine/fleet/family.py', 'def '),
    'ask-to-review': ('machine/fleet/reviews.py', 'def apply_review'),
    'experiments': ('machine/experiments/ledger.py', 'def propose'),
    'handoffs': ('machine/fleet/requests.py', 'def '),
    'task-pages': ('machine/fleet/task_pages.py', 'def '),
    'saved-signins': ('dashboard.html', 'Saved sign-ins'),
    'self-hosted': ('install.sh', '#!'),
    'moving': ('machine/export/moving.py', 'def '),
    'knowledge-export': ('machine/export/knowledge.py', 'def collect'),
    'support-bundle': ('cli.py', "'support-bundle'"),
    'keyboard': ('dashboard.html', 'Search and commands'),
    'share-learnings': ('machine/learning/team_learnings.py', 'def '),
    'error-reports': ('machine/error_feed.py', 'def '),
    'computer-logs': ('machine/system_logs.py', 'def scan'),
    'team-graph': ('machine/shared_graph/core.py', 'def overview'),
    'share-contact': ('machine/people/contact_share.py', 'def contact_send'),
    'help-chat': ('dashboard.html', "helpBox.id='help-panel'"),
    'support-access': ('dashboard.html', 'Support access'),
    'chat-model': ('chat_model.py', 'def turn_args'),
    'ai-connections': ('machine/ai_access.py', 'def handle'),
    'gbrain': ('machine/knowledge/gbrain.py', 'def '),
    'voice-input': ('machine/voice/voice_input.py', 'def pcm'),
    'omarchy': ('machine/omarchy.py', 'def theme'),
    'follow-ups': ('machine/people/follow_ups.py', 'def schedule'),
    'talk-live': ('machine/talk_live.py', 'def lines'),
    'recurring': ('machine/todos/recurring.py', 'def tick'),
    'email-composer': ('machine/app/mail.py', 'def compose_email_action'),
    'lookalike-senders': ('machine/people/lookalike.py', 'def one_apart'),
    'tasks-extension': ('extension/tasks/manifest.json', '"The Machine: Tasks"'),
    'wear-os': ('machine/app/wear.py', 'class WearApp'),
}
# Features that exist in the code but have no article yet, each with the reason. Keep this short.
PENDING = {}
# Where app text may live: the dashboard and the code that writes what it shows.
TEXT_FILES = ('dashboard.html', '*.py', 'machine/**/*.py', '*.mjs', 'helpers/*.mjs', 'connectors/*.py', 'integrations/*.py', 'openclaw-plugin/*.ts', 'install.sh',
              'extension/*.html', 'extension/*.js',
              'extension/tasks/*.html', 'extension/tasks/*.js',  # the browser extensions' own pages (browser.md, tasks-extension.md)
              'mobile/android/wear/src/main/res/values/strings.xml',  # Wear OS watch strings (wear-os.md)
              'mobile/android/app/src/main/res/values/strings.xml')  # the Android app's own screens (mobile-app.md)
# Pages of the public site an article may link to (the control plane's own test checks they exist).
SITE_PAGES = ('/', '/how-it-works', '/demo', '/network', '/pricing', '/open-source', '/security', '/privacy', '/terms',
              '/dpa', '/licenses', '/support', '/help', '/compare')
FIELDS = {'title', 'area', 'summary', 'covers', 'code', 'site', 'order', 'keywords'}  # keywords: words people search with (machine/help/chat.py)
# Values the site fills in from the hosted service's own settings, so a price or a number of days is never out of date
TOKENS = {'{price.standard}', '{price.big}', '{price.seat}', '{price.seat_big}', '{price.network}', '{price.standard_list}',
          '{price.seat_list}', '{price.family_pair}', '{price.family_seat}', '{price.family_pair_list}', '{trial_days}', '{grace_days}'}


def front(text):
    """(fields, body) of an article; fields with a comma list (covers, code, site) as lists."""
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m[1].splitlines():
        key, _, value = line.partition(':')
        fields[key.strip()] = value.strip()
    for key in ('covers', 'code', 'site'):
        fields[key] = [v.strip() for v in fields.get(key, '').split(',') if v.strip()]
    return fields, text[m.end():]


def articles(folder=HELP):
    return {p.stem: front(p.read_text(encoding='utf-8')) for p in sorted(folder.glob('*.md'))}


def literal(path, name):
    for node in ast.parse((ROOT / path).read_text(encoding='utf-8')).body:
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise SystemExit(f'{path} has no {name}')


def features():
    """Every feature id the code has today."""
    html = dashboard_parts.assemble(ROOT)
    nav = re.search(r'<nav aria-label="Sections">(.*?)</nav\s*>', html, re.S)[1]
    settings = re.search(r'const SETTINGS_TABS=(\[.*?\]);', html)[1]
    found = {f'connector:{s}' for s in literal('onboarding.py', 'SERVICES').values()}
    found |= {f'connector:{p.stem}' for p in (ROOT / 'connectors').glob('*.py') if 'SETUP' in p.read_text(encoding='utf-8')}
    found |= {f'tab:{t}' for t in re.findall(r'data-tab="([a-z]+)"', nav)}
    found |= {f'settings:{t}' for t in re.findall(r"\['([a-z]+)','", settings)}
    gone = [f for f, (path, needle) in FEATURES.items() if not (ROOT / path).is_file() or needle not in source(ROOT / path)]
    return found | (set(FEATURES) - set(gone)), gone


def source(path):
    """A file's text; dashboard.html as the page it assembles to, its parts filled in (dashboard_parts)."""
    if path == ROOT / dashboard_parts.PAGE:
        return dashboard_parts.assemble(ROOT)
    return path.read_text(encoding='utf-8', errors='replace')


def app_text():
    return '\n'.join(source(p) for pattern in TEXT_FILES for p in ROOT.glob(pattern) if not p.name.startswith('test_'))


def _py_strings(text):
    """A Python file's string constants, without its docstrings: what it can show, never what a comment says."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return text
    docs = {id(node.body[0].value) for node in ast.walk(tree)
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body
            and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant)}
    return '\n'.join(node.value for node in ast.walk(tree)
                     if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs)


def _uncommented(text):
    """Script and markup without their comments (a // in a string, like a URL, stays)."""
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    return '\n'.join('' if line.lstrip().startswith('//') else re.sub(r'(^|[;{}),\s])//(?:\s|$).*$', r'\1', line)
                     for line in text.split('\n'))


@functools.lru_cache(maxsize=1)
def label_text():
    """The text the app can show: its string literals and markup, not its comments and docstrings. A **label** in an
    article must be in here, so a button that is gone fails even while a comment still names it. Read once a run."""
    return '\n'.join(_py_strings(source(p)) if p.suffix == '.py' else _uncommented(source(p))
                     for pattern in TEXT_FILES for p in ROOT.glob(pattern) if not p.name.startswith('test_'))


# Bold text in an article that isn't the app's own words, each with why. Keep it short: a label the app shows goes in
# its code; one the hosted pages show goes in the article's site:.
NOT_APP_TEXT = {
    'Cedar': 'a voice name, from voice_input.TALK_VOICES',
    'Sign in to Facebook': "Facebook's own page, in the browser the Birthdays template opens",
    'Get a code for your phone number': "Telegram's own sign-in screen",
    'Scan a QR code with Telegram on another device': "Telegram's own sign-in screen",
}
# A placeholder in the app's text ({}, {name} or ${...}), and the stand-ins articles write for one (a number, N, …, <x>)
PLACEHOLDER = re.compile(r'\$\{[^{}]*\}|\{\w*\}')
STAND_IN = re.compile(r'(?<!\w)(?:\d+|N|…|<[^>]+>)(?!\w)')


@functools.lru_cache(maxsize=2)
def label_templates(text):
    """(head, tail) around each placeholder in the app's text ("Sign in with ${s.label}"): a label made from one."""
    return {(m[1], m[2].rstrip()) for m in re.finditer(r'([A-Z][^\'"`<>\n{}$]{3,60}?)(?:\$\{[^{}]*\}|\{\w*\})([^\'"`<>\n{}$]{0,40})', text)}


def shows_label(phrase, text, templates):
    """Whether the app can show this **label**: as it is, made from a template, or around a stand-in for a value."""
    if phrase in text or phrase in NOT_APP_TEXT or not re.search(r'[A-Za-z]', phrase):  # a symbol: ×, ⋯, +
        return True
    # what fills the template is a name or a number ("Sign in with Slack"), never plain words ("Connect it now")
    if any(phrase.startswith(head) and phrase.endswith(tail) and len(phrase) > len(head) + len(tail)
           and re.match(r'[A-Z0-9]', phrase[len(head):]) for head, tail in templates):
        return True
    pieces = [p.strip() for p in STAND_IN.split(phrase) if p.strip()]
    return len(pieces) > 0 and STAND_IN.search(phrase) is not None and all(p in text for p in pieces)


def commands():
    return set(re.findall(r"\badd\('([a-z-]+)'", (ROOT / 'cli.py').read_text(encoding='utf-8')))


def check_copy(name, fields, body, known):
    problems = []
    if '—' in body or '—' in ''.join(map(str, fields.values())):
        problems.append('uses an em dash')
    problems += [f'unknown placeholder {t} (one of {", ".join(sorted(TOKENS))})' for t in
                 set(re.findall(r'\{[^}\s]*\}', body + fields.get('summary', ''))) - TOKENS]
    if len(fields.get('summary', '')) > 160:
        problems.append('summary is over 160 characters')
    problems += [f'says "{w}": the site shows no discounts, proration or VAT-inclusive prices (its help test fails)'
                 for w in ('discount', 'prorat', 'incl. vat') if w in (body + fields.get('summary', '')).lower()]
    for paragraph in re.split(r'\n\s*\n', body):
        if len(paragraph) > 420 and not paragraph.lstrip().startswith(('- ', '1. ')):
            problems.append(f'paragraph over 420 characters: {paragraph[:50]}…')
    for line in body.splitlines():
        text = re.sub(r'^(#{2,3} |- |\d+\. )', '', line.strip())
        if re.match(r'(\*\*)?You\b', text):
            problems.append(f'line starts with "You": {line.strip()[:60]}')
        if re.match(r'#( |#{3,})', line) or line.startswith(('|', '<', '![', '>', '```', '* ')):
            problems.append(f'Markdown the site does not render: {line[:40]}')
    for target in re.findall(r'\]\(([^)]+)\)', body):
        if target.startswith(('https://', 'mailto:')):
            continue
        page = target.split('#')[0]
        if target.startswith('/'):
            if page not in SITE_PAGES:
                problems.append(f'links to {target}, not a page of the site')
        elif not page.endswith('.md') or page[:-3] not in known:
            problems.append(f'links to {target}, not an article')
        elif '#' in target and target.split('#', 1)[1] not in {
                heading_id(h) for h in re.findall(r'^#{2,3} (.+)$', known[page[:-3]][1] or '', re.M)}:
            problems.append(f'links to {target}, a heading {page} does not have')
    return problems


DOCS_LINK = re.compile(r'github\.com/Salesflare/TheMachine/(?:blob|tree)/[^/\s\'"]+/docs/[^\s\'"<>)]*')
HELP_LINK = re.compile(r"(?:themachine\.computer/help/|\$\{HELP\})([a-z0-9-]+)(?:#([a-z0-9-]+))?")


def heading_id(text):
    """The id the site gives a heading (cloud/help.py's anchor())."""
    return re.sub(r'[^a-z0-9]+', '-', re.sub(r'[`*]', '', text).lower()).strip('-')


def app_files():
    """The app's own code, where people read links: the dashboard, task pages, setup and CLI copy."""
    return sorted(p for p in [*ROOT.glob('*.py'), *ROOT.glob('machine/**/*.py'), *ROOT.glob('*.mjs'), *ROOT.glob('helpers/*.mjs'), *ROOT.glob('*.html'),
                              *ROOT.glob('dashboard/*.js'), *ROOT.glob('dashboard/*.html'), *ROOT.glob('connectors/*.py')]
                  if not p.name.startswith('test') and p.parent.name != 'scripts')


def check_links(found, files=None):
    """Links people follow point at a help article (and a heading it has), never at docs/ on GitHub."""
    problems = []
    if files is None and len(files := app_files()) < 200:
        problems.append(f'only {len(files)} app files found to check for links: app_files() looks in the wrong folders')
    for path in files:
        text, name = path.read_text(encoding='utf-8'), path.name if files else path.relative_to(ROOT)
        problems += [f'{name}: links to {m[0]} on GitHub: point it at its help article (themachine.computer/help/<article>)'
                     for m in DOCS_LINK.finditer(text)]
        for slug, part in set(HELP_LINK.findall(text)):
            if slug not in found:
                problems.append(f'{name}: links to the help article {slug}, which docs/help/ does not have')
            elif part and part not in {heading_id(h) for h in re.findall(r'^#{2,3} (.+)$', found[slug][1] or '', re.M)}:
                problems.append(f'{name}: links to {slug}#{part}, a heading {slug} does not have')
    return problems


def check(folder=HELP):
    """The problems found, as 'article: what' lines."""
    found = articles(folder)
    exist, gone = features()
    text, labels, cli = app_text(), label_text(), commands()
    templates = label_templates(labels)
    problems = [f'FEATURES: {f} is gone from {FEATURES[f][0]}: update or delete its article, and this entry' for f in gone]
    problems += trailing_spaces(folder)
    covered = {}
    for name, (fields, body) in found.items():
        where = f'docs/help/{name}.md'
        if not re.fullmatch(r'[a-z0-9-]+', name):  # the site's help sync and the translator take only these names
            problems.append(f'{where}: name it with lowercase letters, digits and dashes only (no underscores)')
        if fields is None:
            problems.append(f'{where}: no front matter')
            continue
        problems += [f'{where}: unknown field {k}' for k in set(fields) - FIELDS]
        problems += [f'{where}: needs {k}' for k in ('title', 'area', 'summary', 'code') if not fields.get(k)]
        if fields.get('area') not in AREAS:
            problems.append(f'{where}: area {fields.get("area")!r} is not one of {", ".join(AREAS)}')
        problems += [f'{where}: code path {p} does not exist' for p in fields['code'] if not (ROOT / p).exists()]
        for f in fields['covers']:
            if f not in exist:
                problems.append(f'{where}: covers {f}, which the code no longer has')
            covered.setdefault(f, name)
        for phrase in set(re.findall(r'\*\*(.+?)\*\*', body)):
            if phrase not in fields['site'] and not shows_label(phrase, labels, templates):
                problems.append(f'{where}: names "{phrase}", which the app no longer shows (or add it to site: if the hosted pages show it)')
        for code in set(re.findall(r'`([^`]+)`', body)):
            if code.startswith('/') and not code.startswith('//') and code.split('?')[0].rstrip('/') not in text and code not in fields['site']:
                problems.append(f'{where}: names the route {code}, which the code no longer has')
            m = re.match(r'assistant ([a-z-]+)', code)
            if m and m[1] not in cli:
                problems.append(f'{where}: names `assistant {m[1]}`, not a command of cli.py')
        problems += [f'{where}: {p}' for p in check_copy(name, fields, body, found)]
        problems += [f'{where}: lists "{s}" under site: but does not use it' for s in fields['site'] if s not in body]
    html = dashboard_parts.assemble(ROOT)
    for links in ('HELP_FOR', 'GRAPH_HELP'):  # Help's link per tab, and per list of the Graph
        listed = re.findall(r"(\w+):'([a-z0-9-]+)'", (re.search(links + r'=\{(.*?)\}', html) or [None, ''])[1])
        if not listed:
            problems.append(f'dashboard.html: {links} lists no help article: this check reads {links}={{tab:\'article\'}}')
        for tab, slug in listed:
            if slug not in found:
                problems.append(f'dashboard.html: {links} sends {tab} to the help article {slug}, which docs/help/ does not have')
    problems += check_links(found)
    for f in sorted(exist - set(covered) - set(PENDING)):
        problems.append(f'{f} has no help article: add one in docs/help/ with "covers: {f}" (or a reason in PENDING)')
    problems += [f'PENDING: {f} has an article now, so take it out of PENDING' for f in PENDING if f in covered]
    problems += [f'PENDING: {f} no longer exists' for f in PENDING if f not in exist]
    return problems + check_translations(found, folder)


def trailing_spaces(folder=HELP):
    """Front matter lines ending in a space or tab, in English and every translation ("covers: " for an empty
    value): the site copies these files byte for byte and its whitespace check refuses them. Write "covers:"."""
    problems = []
    for path in sorted(folder.glob('*.md')) + sorted(folder.glob('*/*.md')):
        m = re.match(r'---\n(.*?)\n---\n', path.read_text(encoding='utf-8'), re.S)
        for n, line in enumerate(m[1].split('\n') if m else [], start=2):
            if line != line.rstrip():
                problems.append(f'docs/help/{path.relative_to(folder).as_posix()}:{n}: trailing whitespace in the front matter')
    return problems


def check_translations(found, folder=HELP):
    """Each language's articles against their English one. Only a current translation is held to it: one made from
    this English (its `translated:` stamp), with the English's headings, paragraphs, list items, link targets and code
    (translate.help_state). One without a stamp, one the English has moved on from, one out of step with it, or an article
    English no longer has, is the daily translator's (scripts/translate.py), and scripts/release.py cut refuses a
    release with any of them."""
    sys.path.insert(0, str(ROOT / 'scripts'))
    import translate
    problems = []
    for sub in sorted(p for p in folder.iterdir() if p.is_dir()):
        for path in sorted(sub.glob('*.md')):
            where, en = f'docs/help/{sub.name}/{path.name}', found.get(path.stem)
            fields, body = front(path.read_text(encoding='utf-8'))
            if fields is None:
                problems.append(f'{where}: no front matter')
                continue
            if '—' in body + str(fields.get('title')) + str(fields.get('summary')):
                problems.append(f'{where}: an em dash')
            if not en or en[0] is None:
                continue
            state = translate.help_state(sub.name, folder / path.name, folder)
            if state != 'current':
                continue
            # translated: the hash of the English it was made from (scripts/translate.py)
            other = {k for k in set(fields) | set(en[0]) if k not in ('title', 'summary', 'translated') and fields.get(k) != en[0].get(k)}
            problems += [f'{where}: {k} differs from the English article' for k in sorted(other)]
            problems +=[f'{where}: links to {slug}.md, which docs/help/ does not have'
                         for slug in re.findall(r'\]\(([a-z0-9-]+)\.md', body) if slug not in found]
    return problems


# An article whose code: names a file this many others name too isn't flagged when that file changes: a change to
# dashboard.html or onboarding.py says nothing about one article in particular.
SHARED_CODE = 5


def changed_without_article(changed, found=None):
    """{article: [its code: files]} for each English article a change touched code of but not the article itself."""
    found = articles() if found is None else found
    changed = set(changed)
    names = {}
    for fields, _ in found.values():
        for path in (fields or {}).get('code', []):
            names[path] = names.get(path, 0) + 1
    return {name: hits for name, (fields, _) in found.items() if fields and f'docs/help/{name}.md' not in changed
            for hits in [[p for p in fields['code'] if p in changed and names[p] <= SHARED_CODE]] if hits}


def note_changed(lines):
    """A GitHub warning on each article whose code changed without it (CI, pull requests): a note, never a failure."""
    for name, paths in sorted(changed_without_article(line.strip() for line in lines if line.strip()).items()):
        print(f'::warning file=docs/help/{name}.md,title=Help article may be out of date::{", ".join(paths)} changed; '
              f'check that docs/help/{name}.md still reads true, and update it in this pull request if not')
    return 0


STAMP = re.compile(r'^translated:[ \t]*(\S*)', re.M)


def stamp_of(text):
    """(stamp, body) of a translation; stamp '' when it has none."""
    fields = re.match(r'---\n(.*?)\n---\n', text, re.S)
    found = STAMP.search(fields[1]) if fields else None
    return (found[1] if found else ''), front(text)[1]


def restamped(before, after):
    """True when the stamp changed to a new one while the body stayed the same (a removed stamp only marks it stale)."""
    (old, old_body), (new, new_body) = stamp_of(before), stamp_of(after)
    return bool(new) and new != old and new_body == old_body


def stamp_problems(base):
    """Each translation under docs/help/<language>/ whose stamp moved since the commit base without a new body."""
    def git(*args):
        return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True)
    changed = git('diff', '--name-only', '--diff-filter=M', base, 'HEAD', '--', 'docs/help/*/*.md')
    if changed.returncode:
        raise SystemExit(f'git diff {base} failed: {changed.stderr.strip()}')
    out = []
    for path in changed.stdout.split():
        before = git('show', f'{base}:{path}')
        if not before.returncode and restamped(before.stdout, (ROOT / path).read_text(encoding='utf-8')):
            out.append(f'{path}: its translated: stamp changed but its text did not. Only the translator '
                       f'(scripts/translate.py) moves a stamp, when it writes a new translation; undo the stamp change.')
    return out


def main():
    if sys.argv[1:2] == ['--changed']:  # the changed paths, one per line, on stdin
        return note_changed(sys.stdin)
    if sys.argv[1:2] == ['--stamps'] and len(sys.argv) == 3:
        problems = stamp_problems(sys.argv[2])
        for p in problems:
            print(f'::error file={p.split(":")[0]},title=Help stamp changed by hand::{p}')
        return 1 if problems else 0
    problems = check()
    for p in problems:
        print(p)
    if problems:
        print(f'\n{len(problems)} problem(s) in the help articles (docs/help/). See scripts/help_check.py.')
        return 1
    print(f'{len(articles())} help articles, all in line with the code.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
