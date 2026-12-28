"""The packages of the skills and the connection (scripts/skill_package.py; docs/ai-connections.md, The skills): one
source, so a packaged skill says what the repository says; and each marketplace's own rules, checked before anyone
uploads one: what Claude's directory blocks, what ClawHub's license asks, what OpenAI refuses."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
sys.path.insert(0, str(ROOT))
import skill_package  # noqa: E402
from machine import own_address  # noqa: E402

# Prices, trials and upsells: never in a skill or the ChatGPT package. Claude's directory takes no advertising either
SELLING = re.compile(r'\b(pric(?:e|es|ing)|trials?|subscri\w+|upgrad\w+|discounts?|billing|checkout|purchas\w+|promotion\w*|free of charge|for free|premium)\b|[$€£]\d', re.I)
LICENSED = re.compile(r'\b(licen[cs]e\w*|AGPL|MIT-0)\b')
TEXT = ('.md', '.json', '.yaml')


def head_of(text):
    """The frontmatter as {name: value}, one line each."""
    return dict(re.findall(r'^([a-z-]+): (.+)$', skill_package.split(text)[0], re.M))


class Sources(unittest.TestCase):
    """Every skill in claude-plugin/skills/."""

    def test_each_is_what_every_marketplace_reads(self):
        names = skill_package.skills()
        self.assertEqual(names[0], 'the-machine')
        self.assertEqual(set(names), set(skill_package.LISTED))  # a new skill gets its title, categories and note
        for name in names:
            with self.subTest(name):
                text = (skill_package.SKILLS / name / 'SKILL.md').read_text(encoding='utf-8')
                self.assertTrue(text.startswith('---\n'))
                head, body = head_of(text), skill_package.split(text)[1]
                self.assertEqual(set(head), {'name', 'description'})  # no allowed-tools, no license: the same file goes everywhere
                self.assertEqual(head['name'], name)
                self.assertRegex(name, r'^[a-z0-9]+(-[a-z0-9]+)*$')
                self.assertNotIn(': ', head['description'])  # plain YAML: a colon would start a map
                self.assertLessEqual(len(head['description']), 320)  # it is in every chat's context
                self.assertLess(len(body.splitlines()), 500)
                for rel in skill_package.files(skill_package.SKILLS / name, hidden=True):
                    self.assertTrue(rel.endswith('.md') and not rel.startswith('scripts/'), rel)  # instructions only
                    said = (skill_package.SKILLS / name / rel).read_text(encoding='utf-8')
                    self.assertLess(len(said), 100_000)
                    self.assertIsNone(SELLING.search(said), rel)
                    self.assertIsNone(LICENSED.search(said), rel)  # ClawHub takes no terms in a skill; LICENSE has them

    def test_the_licenses_say_which_is_which(self):
        self.assertTrue((skill_package.SKILLS / 'LICENSE').read_text(encoding='utf-8').startswith('MIT No Attribution\n'))
        for path in (skill_package.PLUGIN / 'LICENSE', ROOT / 'README.md', ROOT / 'CONTRIBUTING.md'):
            said = ' '.join(path.read_text(encoding='utf-8').split())
            self.assertIn('AGPL-3.0-only', said, path.name)
            self.assertIn('MIT-0', said, path.name)
            self.assertIn('skill texts', said, path.name)
        self.assertEqual(skill_package.manifest()['license'], 'AGPL-3.0-only AND MIT-0')
        self.assertTrue(ROOT.joinpath('LICENSE').read_text(encoding='utf-8').lstrip().startswith('GNU AFFERO GENERAL PUBLIC LICENSE'))

    def test_what_claudes_directory_blocks(self):
        # claude.com/docs/plugins/pre-submission-checklist: a README of 40 words outside code, a license, small files
        readme = re.sub(r'```.*?```|`[^`]*`', '', (skill_package.PLUGIN / 'README.md').read_text(encoding='utf-8'), flags=re.S)
        self.assertGreater(len(readme.split()), 40)
        self.assertIsNone(SELLING.search(readme))
        for rel, data in skill_package.claude_plugin().items():
            self.assertLess(len(data), 2_000_000, rel)
            self.assertRegex(rel, r'^[A-Za-z0-9._/-]+$')


class Packages(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name)

    def test_a_packaged_skill_says_what_the_source_says(self):
        made = skill_package.packages(everything=True)
        for name in skill_package.skills():
            source = (skill_package.SKILLS / name / 'SKILL.md').read_bytes()
            self.assertEqual(made[f'{name}-skill.zip'][f'{name}/SKILL.md'], source)
            self.assertIn(f'{name}/LICENSE', made[f'{name}-skill.zip'])
            self.assertEqual(made[skill_package.PLUGIN_ZIP][f'skills/{name}/SKILL.md'], source)
            self.assertEqual(made[skill_package.OPENAI_ZIP][f'skills/{name}/SKILL.md'], source)
            hub, text = made[f'{name}-clawhub.zip'], source.decode('utf-8')
            self.assertEqual(skill_package.split(hub['SKILL.md'].decode('utf-8'))[1], skill_package.for_openclaw(skill_package.split(text)[1]))
            head = head_of(hub['SKILL.md'].decode('utf-8'))
            self.assertEqual({k: head[k] for k in ('name', 'description')}, head_of(text))
            self.assertEqual((head['version'], json.loads(head['metadata'])), (skill_package.CLAWHUB_VERSION, {'openclaw': {'homepage': 'https://themachine.computer'}}))
            self.assertIn('account', hub['README.md'].decode('utf-8'))  # it asks for the cost and the account
            listed = skill_package.LISTED[name]['clawhub']
            self.assertTrue(1 <= len(listed['categories']) <= 3 and 1 <= len(listed['topics']) <= 5)

    def test_on_clawhub_the_text_is_for_openclaw(self):
        from machine import ai_access
        connect = skill_package.HELP + ' or, in The Machine, Settings, Apps, OpenClaw'
        for name in skill_package.skills():
            source = skill_package.split((skill_package.SKILLS / name / 'SKILL.md').read_text(encoding='utf-8'))[1]
            self.assertEqual([source.count(said) for said, _ in skill_package.NARROWED], [int(name == 'the-machine')] * len(skill_package.NARROWED))
            text = skill_package.for_openclaw(source)
            named = re.findall(r'`the-machine__(\w+)`', text)
            self.assertEqual({n for n in named if n not in ai_access.TOOLS}, set(), name)  # its tools, with the server's name as OpenClaw shows them
            self.assertEqual([n for n in ai_access.TOOLS if re.search(rf'(?<!the-machine__)\b{n}\b' if '_' in n else f'`{n}`', text)], [], name)
            self.assertEqual((text.count(connect), text.count(skill_package.HELP)), (source.count(skill_package.HELP),) * 2)
            self.assertNotRegex(text, r'Claude|ChatGPT|OAuth')
            # nothing else differs
            back, was = text.replace('the-machine__', '').replace(connect, skill_package.HELP).split('\n\n'), source
            for said, instead in skill_package.NARROWED:
                was = was.replace(said, instead)
            self.assertEqual([p for p in back if p.strip() not in {s.strip() for s in was.split('\n\n')}], [back[1]], name)
        row = (ROOT / 'dashboard/settings-ai-tools.js').read_text(encoding='utf-8')
        self.assertEqual(sorted(re.search(r'for s in ([^;]+);', row)[1].split()), sorted(skill_package.skills()))  # all of them, in the command it shows
        plugin = (ROOT / 'openclaw-plugin/review-recovery.ts').read_text(encoding='utf-8')
        self.assertEqual((own_address.SKILL_SIGN, f"'{own_address.SKILL_SIGN}'" in plugin), (skill_package.HELP, True))  # how our own runs know them

    def test_the_openai_package_is_what_its_portal_reads(self):
        # developers.openai.com/plugins/deploy/submission: root plugin.json and mcp.json with the sign-in, never .app.json or hooks
        box = skill_package.packages(everything=True)[skill_package.OPENAI_ZIP]
        self.assertFalse([rel for rel in box if rel.startswith('.') or 'hooks' in rel or rel.endswith('.app.json')])
        plugin, listing = json.loads(box['plugin.json']), json.loads(box['plugin.json'])['extensions']['com.openai']['interface']
        self.assertEqual(plugin['name'], 'the-machine')
        self.assertLessEqual(len(plugin['keywords']), 25)
        for field, most in (('displayName', 30), ('shortDescription', 30), ('longDescription', 4000), ('developerName', 80)):
            self.assertTrue(1 <= len(listing[field]) <= most, field)
        for field in ('websiteURL', 'supportURL', 'privacyPolicyURL', 'termsOfServiceURL'):
            self.assertTrue(listing[field].startswith('https://'), field)
        self.assertTrue(len(listing['defaultPrompt']) <= 3 and all(len(p) <= 128 for p in listing['defaultPrompt']))
        self.assertIn(listing['logo'].removeprefix('./'), box)
        [server] = json.loads(box['mcp.json'])['mcpServers'].values()
        claude = json.loads((skill_package.PLUGIN / '.mcp.json').read_text(encoding='utf-8'))['mcpServers']['the-machine']
        self.assertEqual((server['type'], server['url']), ('streamable-http', claude['url']))
        auth = server['extensions']['com.openai']['auth']
        self.assertEqual((auth['type'], auth['client']), ('oauth', {'mode': 'dcr'}))
        self.assertTrue(all(auth[k].startswith('https://') for k in ('authorizationUrl', 'tokenUrl', 'registrationUrl')))
        for rel, data in box.items():
            if rel.endswith(TEXT):
                self.assertIsNone(SELLING.search(data.decode('utf-8')), rel)
                self.assertIsNone(re.search(r'signup|/pricing', data.decode('utf-8')), rel)

    def test_everything_is_packed_the_same_each_time(self):
        first, again = skill_package.pack(self.out / 'a', everything=True), skill_package.pack(self.out / 'b', everything=True)
        self.assertEqual([p.name for p in first], list(skill_package.packages(everything=True)))
        self.assertEqual([p.read_bytes() for p in first], [p.read_bytes() for p in again])
        for path in first:
            with zipfile.ZipFile(path) as box:
                self.assertIsNone(box.testzip())

    def test_the_release_run_needs_only_the_script_and_the_plugin(self):
        # desktop.yml checks out these two and nothing else
        (self.out / 'src' / 'scripts').mkdir(parents=True)
        shutil.copy(ROOT / 'scripts' / 'skill_package.py', self.out / 'src' / 'scripts')
        shutil.copytree(ROOT / 'claude-plugin', self.out / 'src' / 'claude-plugin')
        said = subprocess.run([sys.executable, str(self.out / 'src' / 'scripts' / 'skill_package.py'), str(self.out / 'zips')],
                              capture_output=True, text=True, check=True).stdout
        self.assertEqual(sorted(Path(line).name for line in said.split()), sorted(skill_package.RELEASED.values()))


if __name__ == '__main__':
    unittest.main()
