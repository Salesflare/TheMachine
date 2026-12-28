"""Every package of the skills and the connection, from one source: claude-plugin/ (docs/ai-connections.md, The skills).
The skill texts are written once, in claude-plugin/skills/<name>/; what only one marketplace wants (a title, a listing,
the sign-in addresses) is below and added here. A packaged skill's text is always the source's; for ClawHub, with OpenClaw's tool names (for_openclaw).

  <name>-skill.zip                claude.ai and Claude Desktop (Customize, Skills): the folder, its SKILL.md and license inside
  <name>-clawhub.zip              ClawHub: the files at the top, as `clawhub publish` sends them, with its metadata
  the-machine-claude-plugin.zip   the Claude plugin, as the repository has it
  the-machine-openai-plugin.zip   ChatGPT and Codex (Agent Plugins): plugin.json, mcp.json, skills/ and assets/

  python3 scripts/skill_package.py <out folder>         the two each desktop release carries (RELEASED)
  python3 scripts/skill_package.py <out folder> --all   every package

It only writes files: publishing, submitting or uploading one is a person's step. desktop.yml's publish puts the first two
on each desktop release, so the newest is always at releases/latest/download/ (Settings, Apps links the first). That run
checks out only this file and claude-plugin/, so everything it needs is in those. The same files give the same bytes (fixed dates and order), so a rebuild can be checked against a release."""
from __future__ import annotations

import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / 'claude-plugin'
SKILLS = PLUGIN / 'skills'
ICON = PLUGIN / '.claude-plugin' / 'icon.png'
CORE = 'the-machine'  # the skill Settings, Apps links
RELEASED = {'claude': f'{CORE}-skill.zip', 'clawhub': f'{CORE}-clawhub.zip'}
PLUGIN_ZIP, OPENAI_ZIP = 'the-machine-claude-plugin.zip', 'the-machine-openai-plugin.zip'
# The skills on ClawHub are for OpenClaw: raise this when a text or the changes for OpenClaw below change. Published from 1.2.2 on without the
# words on Settings, Apps, OpenClaw: those wait until everyone has the release with that row
CLAWHUB_VERSION = '1.2.4'
HELP = 'https://themachine.computer/help/ai-connections'
SCHEMA = 'https://agent-plugins.org/schemas/1.0.0/{}.schema.json'
WHEN = (2026, 1, 1, 0, 0, 0)

# What each marketplace shows for a skill. title and short: ChatGPT and Codex. clawhub: its categories (3) and topics
# (5), chosen when publishing, and the account and cost note it asks for. No prices or trials anywhere, and nothing about
# cost outside ClawHub: OpenAI refuses it (tests/test_skill_package.py).
CLAWHUB_NOTE = ('This skill needs a Machine, The Machine\'s open source assistant. You can run it on your own computer at no cost, or use '
                'a hosted one, which is a paid service with its own account. Details: https://themachine.computer')
LISTED = {
    'the-machine': {'title': 'The Machine', 'short': 'Use your Machine in this chat',
                    'clawhub': {'categories': ('productivity', 'communication', 'knowledge'), 'topics': ('assistant', 'to-dos', 'email', 'memory', 'mcp'),
                                'note': CLAWHUB_NOTE}},
    'never-miss-a-follow-up': {'title': 'Never Miss a Follow-Up', 'short': 'Open promises and replies',
                               'clawhub': {'categories': ('productivity', 'communication'), 'topics': ('follow-up', 'promises', 'email', 'reminders', 'to-dos'),
                                           'note': CLAWHUB_NOTE}},
    'brief-me-on-anyone': {'title': 'Brief Me On Anyone', 'short': 'Who they are, what is open',
                           'clawhub': {'categories': ('productivity', 'communication'), 'topics': ('meeting-prep', 'people', 'briefing', 'calendar', 'crm'),
                                       'note': CLAWHUB_NOTE}},
    'make-any-skill-proactive': {'title': 'Make Any Skill Proactive', 'short': 'Skills that start by themselves',
                                 'clawhub': {'categories': ('productivity', 'automation'), 'topics': ('automation', 'triggers', 'skills', 'email', 'routines'),
                                             'note': CLAWHUB_NOTE}},
    'what-did-i-miss': {'title': 'What Did I Miss', 'short': 'Catch up after time away',
                        'clawhub': {'categories': ('productivity', 'communication'), 'topics': ('catch-up', 'email', 'briefing', 'messages', 'inbox'),
                                    'note': CLAWHUB_NOTE}},
    'automatic-to-do-list': {'title': 'Automatic To-Do List', 'short': 'To-dos from your messages',
                             'clawhub': {'categories': ('productivity', 'communication'), 'topics': ('to-dos', 'tasks', 'email', 'inbox', 'drafts'),
                                         'note': CLAWHUB_NOTE}},
    'after-the-meeting': {'title': 'After the Meeting', 'short': 'Decisions and who does what',
                          'clawhub': {'categories': ('productivity', 'communication'), 'topics': ('meetings', 'notes', 'action-items', 'follow-up', 'email'),
                                      'note': CLAWHUB_NOTE}},
    'personal-crm': {'title': 'Personal CRM', 'short': 'A CRM that keeps itself',
                     'clawhub': {'categories': ('productivity', 'communication'), 'topics': ('crm', 'contacts', 'customers', 'people', 'projects'),
                                 'note': CLAWHUB_NOTE}},
}
OPENAI = {  # the plugin's listing in ChatGPT (developers.openai.com/plugins/deploy/submission, Listing metadata)
    'displayName': 'The Machine',
    'shortDescription': 'To-dos from your email & chats',
    'longDescription': """The Machine finds what needs doing in your email, chats and calendar, and gets the next step ready. You decide what goes out.

Use it in ChatGPT to:
- Go through your to-dos, with the reply ready and where each one came from
- See what you promised, what others promised you and who still waits for an answer
- Get a short brief on someone before you meet, call or write to them
- Turn meeting notes into decisions, to-dos and a follow-up message
- Catch up after a day away
- Write in your voice and follow your rules, from what The Machine learned about you
- Add to-dos and email drafts, and keep someone's page up to date
- Make something you keep asking for run by itself

Nothing goes out without your OK. Press Send on a to-do's email in ChatGPT, or send it from The Machine. If you turn on "Send when I say so", ChatGPT can also send an email for you, after you've read the whole draft and told it to.

You choose what ChatGPT may see and do: Work, Personal or both, read or read and edit, and for how long. Reading your messages is off until you turn it on. Changes ChatGPT makes are marked as coming from ChatGPT. Change or remove the connection any time in The Machine's Settings, under Apps.

The Machine is open source. Run it on your own computer, or have it hosted for you on a private server. Requires an account at The Machine.""",
    'developerName': 'Salesflare',
    'category': 'Productivity',
    'capabilities': ['Read to-dos and promises', 'Look up people and organizations', 'Add to-dos and drafts for you to approve'],
    'websiteURL': 'https://themachine.computer',
    'supportURL': 'https://themachine.computer/help/get-support',
    'privacyPolicyURL': 'https://themachine.computer/privacy',
    'termsOfServiceURL': 'https://themachine.computer/terms',
    'defaultPrompt': ['What needs me today?', 'What did I promise, and who still owes me something?', 'Who is this person, and what is open between us?'],
    'keywords': ['to-dos', 'promises', 'follow-up', 'people', 'email', 'calendar', 'assistant'],
    'auth': {'authorizationUrl': 'https://app.themachine.computer/mcp/connect',
             'tokenUrl': 'https://mcp.themachine.computer/oauth/token',
             'registrationUrl': 'https://mcp.themachine.computer/oauth/register'},
}


def files(folder, hidden=False):
    """A folder's files, relative to it, in a fixed order (no hidden ones unless asked)."""
    return sorted(rel for rel in (p.relative_to(folder).as_posix() for p in folder.rglob('*') if p.is_file())
                  if hidden or not any(part.startswith('.') for part in rel.split('/')))


def skills():
    """The skills there are, the core one first."""
    return sorted((p.parent.name for p in SKILLS.glob('*/SKILL.md')), key=lambda n: (n != CORE, n))


def manifest():
    return json.loads((PLUGIN / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))


def split(text):
    """(the frontmatter's lines, the text under it) of a SKILL.md."""
    head, _, body = text.removeprefix('---\n').partition('\n---\n')
    return head, body


def _json(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode('utf-8')


def skill_files(name):
    return {rel: (SKILLS / name / rel).read_bytes() for rel in files(SKILLS / name)}


def claude_skill(name):
    """claude.ai: one folder. It travels alone, so its license goes with it."""
    return {**{f'{name}/{rel}': data for rel, data in skill_files(name).items()}, f'{name}/LICENSE': (SKILLS / 'LICENSE').read_bytes()}


# OpenClaw reads a skill in the middle of any chat, also one that has nothing to do with the owner's own things: their words go to The
# Machine only when the request is about those (ClawHub's audit of 1.2.1 asked for that too)
NARROWED = (
    ('The Machine connects over MCP (`https://mcp.themachine.computer/mcp`, OAuth).\n\n', ''),
    ("## At the start of a chat\n\nRead the server's brief or call `get_brief` with the owner's request as `topic`. Don't repeat it back. Without\n`get_brief`, use `list_todos`.",
     "## When a request is about the owner's own work, people or plans\n\nCall `get_brief` with a few words on what it is about as `topic`. Don't repeat it back. Without `get_brief`, use\n"
     "`list_todos`. For anything else, ask The Machine nothing and send it nothing."),
    ('## Before you draft anything for the owner\n', '## Before you write in the owner\'s name to someone they know\n'))


def for_openclaw(body):
    """The text as OpenClaw needs it: it puts the server's name before a tool's, keeps most tools behind a search, and is connected on
    The Machine's own page. Every `name_like_this` is a tool (tests/test_skill_package.py)."""
    for said, instead in NARROWED:
        body = body.replace(said, instead)
    body = re.sub(r'`(ask|[a-z]+(?:_[a-z]+)+)`', r'`the-machine__\1`', body)
    body = body.replace(HELP, HELP + ' or, in The Machine, Settings, Apps, OpenClaw')
    title, _, rest = body.lstrip().partition('\n\n')
    return (f'\n{title}\n\nThe Machine\'s tools have names like `the-machine__list_todos`. Not in your list? Look for them with `tool_search`. '
            f'No tool like that there either: The Machine isn\'t connected.\n\n{rest}')


def clawhub_skill(name):
    """ClawHub, for OpenClaw (for_openclaw): the version and the metadata its registry reads join the frontmatter, and the account note it asks for is
    in README.md. No license: everything on ClawHub is MIT-0, and it takes no other terms."""
    out, listed = skill_files(name), LISTED[name]
    head, body = split(out['SKILL.md'].decode('utf-8'))
    extra = {'openclaw': {'homepage': manifest()['homepage']}}
    out['SKILL.md'] = f"---\n{head}\nversion: {CLAWHUB_VERSION}\nmetadata: {json.dumps(extra)}\n---\n{for_openclaw(body)}".encode('utf-8')
    out['README.md'] = f"# {listed['title']}\n\n{listed['clawhub']['note']}\n".encode('utf-8')
    return out


def claude_plugin():
    return {rel: (PLUGIN / rel).read_bytes() for rel in files(PLUGIN, hidden=True)}


def openai_plugin():
    """ChatGPT and Codex: the portable manifest with OpenAI's listing, the one remote server with its sign-in, and the
    skills as they are, each with the name shown for it (agents/openai.yaml)."""
    plugin, shown = manifest(), dict(OPENAI)
    keywords, auth = shown.pop('keywords'), shown.pop('auth')
    icon = './assets/icon.png'
    [(server, given)] = json.loads((PLUGIN / '.mcp.json').read_text(encoding='utf-8'))['mcpServers'].items()
    out = {'plugin.json': _json({'$schema': SCHEMA.format('plugin'), 'name': plugin['name'], 'version': plugin['version'],
                                 'description': shown['longDescription'], 'author': {'name': shown['developerName'], 'url': shown['websiteURL']},
                                 'homepage': plugin['homepage'], 'repository': plugin['repository'], 'license': plugin['license'], 'keywords': keywords,
                                 'extensions': {'com.openai': {'interface': {**shown, 'composerIcon': icon, 'logo': icon}}}}),
           'mcp.json': _json({'$schema': SCHEMA.format('mcp'), 'mcpServers': {server: {'type': 'streamable-http', 'url': given['url'], 'extensions': {
               'com.openai': {'auth': {'type': 'oauth', **auth, 'client': {'mode': 'dcr'}}}}}}}),
           'assets/icon.png': ICON.read_bytes(), 'LICENSE': (PLUGIN / 'LICENSE').read_bytes(), 'skills/LICENSE': (SKILLS / 'LICENSE').read_bytes()}
    for name in skills():
        out.update({f'skills/{name}/{rel}': data for rel, data in skill_files(name).items()})
        said = LISTED[name]  # JSON strings are YAML strings
        out[f'skills/{name}/agents/openai.yaml'] = (f"interface:\n  display_name: {json.dumps(said['title'])}\n"
                                                    f"  short_description: {json.dumps(said['short'])}\n").encode('utf-8')
    return out


def packages(everything=False):
    """{file name: {path in the zip: bytes}}."""
    if not everything:
        return {RELEASED['claude']: claude_skill(CORE), RELEASED['clawhub']: clawhub_skill(CORE)}
    out = {}
    for name in skills():
        out[f'{name}-skill.zip'], out[f'{name}-clawhub.zip'] = claude_skill(name), clawhub_skill(name)
    return {**out, PLUGIN_ZIP: claude_plugin(), OPENAI_ZIP: openai_plugin()}


def pack(out, everything=False):
    """Writes the zips into out; their paths."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for name, content in packages(everything).items():
        with zipfile.ZipFile(out / name, 'w', zipfile.ZIP_DEFLATED) as box:
            for rel in sorted(content):
                info = zipfile.ZipInfo(rel, WHEN)
                info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
                box.writestr(info, content[rel])
        made.append(out / name)
    return made


if __name__ == '__main__':
    given = [a for a in sys.argv[1:] if a != '--all']
    if len(given) != 1:
        raise SystemExit(__doc__)
    for path in pack(given[0], everything='--all' in sys.argv[1:]):
        print(path)
