"""The Machine's own skills over MCP (machine/ai/skill_serve.py, docs/ai-connections.md, Skills over MCP; SEP-2640): what
skills/list says of a file is what resources/read gives, in both eras; off, nothing changes; and a connection that is
off reads nothing."""
import hashlib
import tempfile
from pathlib import Path
from unittest.mock import patch

from machine import ai_access
from machine.ai import apps as ai_apps
from machine.ai import skill_serve as ai_skill_serve
from test_ai_access import LISTED, Base

CORE = 'skill://the-machine/SKILL.md'
MODERN = {'_meta': {ai_access.META_VERSION: ai_access.MODERN[0]}}


class Serve(Base):
    def setUp(self):
        super().setUp()
        self.key = self.signed_in('read')[1]['access_token']

    def rpc(self, method, params=None):
        return self.call(self.key, method, params)[2]

    def test_off_nothing_changes(self):
        for value in (None, False, 'yes'):  # only true turns it on
            self.app.config['ai_skills_mcp'] = value
            said = self.rpc('initialize', {})['result']['capabilities']
            self.assertFalse({'resources', 'extensions'} & set(said))
            for method in ('skills/list', 'skills/get', 'resources/list', 'resources/read'):
                self.assertEqual(self.rpc(method, {'uri': CORE})['error']['code'], -32601, method)

    def test_the_list_names_every_file_as_it_reads(self):
        self.app.config.pop('ai_skills_mcp')
        for params in ({}, MODERN):
            found = self.rpc('skills/list', params)['result']
            self.assertEqual(found.get('resultType'), 'complete' if params else None)
            hints = {k: found[k] for k in ('ttlMs', 'cacheScope') if k in found}
            self.assertEqual(hints, {'ttlMs': 0, 'cacheScope': 'private'} if params else {})
            self.assertEqual({s['uri'] for s in found['skills']}, {f'skill://{p.parent.name}/SKILL.md' for p in ai_skill_serve.FOLDER.glob('*/SKILL.md')})
            self.assertEqual(found['skills'][0]['uri'], CORE)
            for skill in found['skills']:
                name = skill['uri'].split('/')[-2]
                self.assertEqual(skill['frontmatter']['name'], name)
                self.assertIn(skill['uri'], [r['uri'] for r in skill['resources']])
                for file in skill['resources']:
                    [content] = self.rpc('resources/read', {'uri': file['uri'], **params})['result']['contents']
                    data = content['text'].encode('utf-8')
                    self.assertEqual((file['digest'], file['size']), ('sha256:' + hashlib.sha256(data).hexdigest(), len(data)))
                    self.assertEqual(data, (ai_skill_serve.FOLDER / file['uri'].removeprefix('skill://')).read_bytes())
                one = self.rpc('skills/get', {'uri': skill['uri'], **params})['result']
                self.assertEqual(one['skill'], skill)
                self.assertFalse({'ttlMs', 'cacheScope'} & one.keys())

    def test_both_eras_name_the_extension_and_the_tools_stay(self):
        self.app.config.pop('ai_skills_mcp')
        want = {ai_skill_serve.EXTENSION: {'directoryRead': False}}
        self.assertEqual(self.rpc('initialize', {})['result']['capabilities']['extensions'], want)
        self.assertEqual(self.rpc('server/discover', MODERN)['result']['capabilities']['extensions'], want)
        tools = self.rpc('tools/list')['result']['tools']
        self.assertEqual(([t['name'] for t in tools], [t for t in tools if '_meta' in t]), (LISTED, []))

    def test_beside_the_apps_each_keeps_its_own_scheme(self):
        self.app.config.pop('ai_skills_mcp')
        self.app.config['ai_apps'] = True
        listed = {r['uri'].split('://')[0] for r in self.rpc('resources/list')['result']['resources']}
        self.assertEqual(listed, {'ui', 'skill'})

    def test_nothing_else_on_the_computer_is_read(self):
        self.app.config.pop('ai_skills_mcp')
        for uri in ('skill://the-machine/../../.mcp.json', 'skill://../LICENSE', 'skill:///etc/passwd', 'skill://the-machine/', 'file:///etc/passwd', '', None, 7, ['x']):
            self.assertIn('error', self.rpc('resources/read', {'uri': uri}), uri)
            self.assertEqual(self.rpc('skills/get', {'uri': uri})['error']['code'], -32602, uri)

    def test_a_connection_that_is_off_or_over_its_rate_reads_nothing(self):
        self.app.config.pop('ai_skills_mcp')
        with patch.object(self.app.ai_limiter, 'allow', return_value=False):
            self.assertIn('Too many', self.rpc('skills/list')['error']['message'])
        with self.db() as db:
            ai_access.change(db, db.execute('SELECT id FROM ai_connections').fetchone()[0], level='off')
        status, _, reply = self.call(self.key, 'skills/list')
        self.assertTrue(status == 401 or reply['error'])
        self.assertNotIn('result', reply or {})

    def test_a_broken_skills_manifest_leaves_the_connection_and_apps_working(self):
        self.app.config.pop('ai_skills_mcp')
        self.app.config.pop('ai_apps')
        with tempfile.TemporaryDirectory() as folder, patch.object(ai_skill_serve, 'FOLDER', Path(folder)):
            ai_skill_serve.built.cache_clear()
            self.addCleanup(ai_skill_serve.built.cache_clear)
            self.assertIn('result', self.rpc('initialize', {}))
            for params in ({}, MODERN):
                with self.assertLogs('personal-assistant', level='WARNING') as log:
                    self.assertEqual(self.rpc('skills/list', params)['result']['skills'], [])
                    resources = self.rpc('resources/list', params)['result']['resources']
                self.assertTrue(all('ai skills left out error=FileNotFoundError' in line for line in log.output))
                self.assertEqual([r['uri'] for r in resources], [ai_apps.built()['todos'][0]])
            self.assertIn('result', self.rpc('tools/list'))

    def test_a_skill_with_more_files_lists_them_all(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ('zeta', 'the-machine'):
                Path(folder, name, 'references').mkdir(parents=True)
                Path(folder, name, 'SKILL.md').write_text(f'---\nname: {name}\ndescription: What it does.\n---\n\nText')
            Path(folder, 'zeta', 'references', 'more.md').write_text('More')
            Path(folder, 'files.txt').write_text('the-machine/SKILL.md\nzeta/SKILL.md\nzeta/references/more.md\n')
            made = ai_skill_serve.entries(folder)
        self.assertEqual(list(made), [CORE, 'skill://zeta/SKILL.md'])
        self.assertEqual([r['uri'] for r in made['skill://zeta/SKILL.md'][0]['resources']], ['skill://zeta/SKILL.md', 'skill://zeta/references/more.md'])

    def test_only_the_listed_regular_files_go_out(self):
        with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as outside:
            Path(outside, 'secret.md').write_text('Secret')
            for name in ('the-machine', 'stray'):
                Path(folder, name).mkdir()
                Path(folder, name, 'SKILL.md').write_text(f'---\nname: {name}\ndescription: What it does.\n---\n\nText')
            Path(folder, 'the-machine', 'notes.md').write_text('Not listed')
            Path(folder, 'the-machine', 'link.md').symlink_to(Path(outside, 'secret.md'))
            Path(folder, 'the-machine', 'more').symlink_to(outside)
            Path(folder, 'files.txt').write_text('the-machine/SKILL.md\nthe-machine/link.md\nthe-machine/more/secret.md\nthe-machine/gone.md\n')
            made = ai_skill_serve.entries(folder)
        self.assertEqual({uri: list(files) for uri, (_, files) in made.items()}, {CORE: [CORE]})

    def test_the_list_has_every_shipped_file(self):
        """files.txt is what the repository has, so a new skill is served and packed once it is listed."""
        there = {p.relative_to(ai_skill_serve.FOLDER).as_posix() for p in ai_skill_serve.FOLDER.glob('*/**/*') if p.is_file()}
        self.assertEqual(sorted((ai_skill_serve.FOLDER / 'files.txt').read_text().split()), sorted(there))
