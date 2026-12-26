"""Building an approved-to-be website change (machine/experiments/build.py): one boxed tool and no other, nothing read out of the
folder but plain files, a patch made by our own git, and any no along the way leaves the proposal without code."""
import json
import os
from pathlib import Path
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

from machine.experiments import box, build, repository
from test_experiments_box import CANNOT
from test_experiments_repository import Site

PAGES = [{'topic': 'pricing', 'where': '', 'title': 'What Acme costs', 'text': '## Price\n\nWe charge 10 a month. There is no setup fee, and you can stop any month.'}]
MADE = '# What Acme costs\n\n## Price\n\nWe charge 10 a month. There is no setup fee, and you can stop any month.\n'


class Export(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work, self.before = Path(tmp.name) / 'work', {'index.md': b'Hello\n', 'a/b.md': b'Deep\n'}
        (self.work / 'a').mkdir(parents=True)
        for name, data in self.before.items():
            (self.work / name).write_bytes(data)
        self.out = Path(tmp.name) / 'secret'
        self.out.write_text('secret')

    def refused(self, why):
        with self.assertRaisesRegex(build.Nothing, why):
            build.export(self.work, self.before)

    def test_new_changed_and_gone(self):
        self.assertEqual(build.export(self.work, self.before), {})
        (self.work / 'index.md').write_text('Hi\n')
        (self.work / 'a/b.md').unlink()
        (self.work / 'c.md').write_text('New\n')
        (self.work / 'node_modules').mkdir()
        (self.work / 'node_modules/x.js').write_text('left by a build')
        self.assertEqual(build.export(self.work, self.before), {'index.md': b'Hi\n', 'c.md': b'New\n', 'a/b.md': None})

    def test_a_built_folder_the_repository_keeps_is_not_gone(self):
        self.assertEqual(build.export(self.work, {**self.before, 'dist/app.js': b'x'}), {})

    def test_links_pipes_and_second_names(self):
        for make in (lambda p: p.symlink_to(self.out), lambda p: p.symlink_to(self.out.parent), lambda p: os.link(self.out, p), os.mkfifo):
            with self.subTest():
                make(self.work / 'x')
                self.refused('kind')
                (self.work / 'x').unlink()

    def test_a_folder_swapped_for_a_link(self):
        (self.work / 'a/b.md').unlink()
        (self.work / 'a').rmdir()
        (self.work / 'a').symlink_to(self.out.parent)
        self.refused('kind')

    def test_git_data_names_and_sizes(self):
        (self.work / 'a/.GIT').mkdir()
        self.refused('git')
        (self.work / 'a/.GIT').rmdir()
        (self.work / 'INDEX.md').write_text('x')
        self.refused('names')
        (self.work / 'INDEX.md').unlink()
        with open(self.work / 'hole', 'wb') as f:
            f.truncate(1 << 34)
        self.refused('much')
        (self.work / 'hole').unlink()
        for n in range(build.CHANGED + 1):
            (self.work / f'n{n}').write_text('x')
        self.refused('much')

    def test_a_name_with_a_line_break(self):
        (self.work / 'a\nb').write_text('x')
        self.refused('read')


class Says(unittest.TestCase):
    def test_the_pages_words_and_little_else(self):
        diff = lambda text: '+++ b/x\n' + ''.join('+' + line + '\n' for line in text.splitlines())
        self.assertTrue(build.says(diff(MADE), PAGES))
        self.assertTrue(build.says(diff('<h1>What Acme costs</h1><h2>Price</h2><p>We charge 10 a month. There is no setup fee, and you can stop any month.</p>'), PAGES))
        self.assertFalse(build.says(diff(MADE.replace('no setup fee', 'a small setup charge of 99')), PAGES))
        self.assertFalse(build.says(diff(MADE + 'We are the best of all. ' * 20), PAGES))

    def test_a_menu_on_every_page_is_not_more_text(self):  # as the first real build made it: refused then
        menu = '<nav><a href="index.html">Home</a> <a href="prices.html">Prices</a> <a href="about.html">About us</a> <a href="team.html">Team</a>'
        page, link = ['diff --git a/costs.md b/costs.md', *('+' + line for line in MADE.splitlines())], ' <a href="what-acme-costs.html">What Acme costs</a></nav>'
        edit = lambda n, more='': [f'diff --git a/{n}.html b/{n}.html', f'-{menu}</nav>', f'+{menu}{link}{more}']
        for pages in (1, 5, 60):
            self.assertTrue(build.says('\n'.join([*page, *(line for n in range(pages) for line in edit(n))]), PAGES), pages)
        self.assertFalse(build.says('\n'.join([*page, *edit(1, 'We are the best of all. ' * 20)]), PAGES))
        self.assertFalse(build.says('\n'.join([*page, *(line for n in range(20) for line in edit(n, f'Another claim number {n} here.'))]), PAGES))


# Stands in for Claude Code: says what tools it has, uses the server it was given as the real one does, and ends
CLAUDE = textwrap.dedent('''
    #!{python}
    import json, os, subprocess, sys
    args = sys.argv[1:]
    text = sys.stdin.read()
    server = json.loads(args[args.index('--mcp-config') + 1])['mcpServers']['box']
    print(json.dumps({{'type': 'system', 'subtype': 'init', 'tools': {tools}, 'mcp_servers': [{{'name': 'box', 'status': 'connected'}}]}}), flush=True)
    p = subprocess.Popen([server['command'], *server['args']], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    def call(n, method, **params):
        p.stdin.write(json.dumps({{'jsonrpc': '2.0', 'id': n, 'method': method, 'params': params}}) + '\\n'); p.stdin.flush()
        return json.loads(p.stdout.readline())
    call(1, 'initialize', protocolVersion='2025-06-18')
    p.stdin.write(json.dumps({{'jsonrpc': '2.0', 'method': 'notifications/initialized'}}) + '\\n')
    assert [t['name'] for t in call(2, 'tools/list')['result']['tools']] == ['run']
    assert 'error' in call(3, 'tools/call', name='read', arguments={{'path': '/etc/passwd'}})
    said = call(4, 'tools/call', name='run', arguments={{'command': {command!r}}})
    open({log!r}, 'w').write(json.dumps([args, dict(os.environ).get('ANTHROPIC_API_KEY'), os.listdir('.'), said['result']]))
    print(json.dumps({{'type': 'result', 'subtype': 'success', 'is_error': False, 'result': 'Done', 'usage': {{'input_tokens': 5, 'cache_read_input_tokens': 900, 'output_tokens': 7}}}}))
''').lstrip()


class Building(Site):
    def setUp(self):
        super().setUp()
        self.log = str(self.bare.parent / 'log')

    def claude(self, command='true', tools=(build.TOOL,)):
        path = self.bare.parent / 'claude'
        path.write_text(CLAUDE.format(python=sys.executable, tools=list(tools), command=command, log=self.log))
        path.chmod(0o755)
        return {**self.app.config, 'claude': str(path)}

    def test_only_the_boxed_tool(self):
        said = []
        with mock.patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'key'}):
            done, used = build.hands(self.claude('ls'), 'Do it', 'anthropic/claude-x', lambda command: (said.append(command) or 'index.md', False))
        args, key, folder, result = json.loads(Path(self.log).read_text())
        self.assertEqual((done, used, said, key, folder), (True, 12, ['ls'], None, []))
        self.assertEqual(result, {'content': [{'type': 'text', 'text': 'index.md'}], 'isError': False})
        self.assertEqual((args[args.index('--tools') + 1], args[args.index('--allowedTools') + 1], args[args.index('--setting-sources') + 1]), ('', build.TOOL, ''))
        self.assertIn('--strict-mcp-config', args)

    def test_any_other_tool_ends_it_before_it_does_a_thing(self):
        for tools in ((), (build.TOOL, 'Bash'), ('Read',)):
            with self.subTest(tools=tools), self.assertRaisesRegex(build.Nothing, 'tools'):
                build.hands(self.claude(tools=tools), 'Do it', 'anthropic/claude-x', lambda command: ('', False))

    def made(self, do, done=True):
        """build() with a stand-in at work: do(folder) changes the files as a command in the box would."""
        rooms, real = [], box.Box

        def room(files):
            rooms.append(real(files))
            return rooms[-1]

        def work(config, text, model, inside):
            self.assertIn('What Acme costs', text)
            do(rooms[0].work)
            return done, 50
        with mock.patch.object(box, 'Box', room):
            return build.build(self.app.config, self.hub, 'main', PAGES, 'anthropic/claude-x', work)

    def test_a_built_page_becomes_a_patch_that_lands_as_it_is(self):
        code, used = self.made(lambda w: (w / 'costs.md').write_text(MADE))
        self.assertEqual((used, code['base'], code['into'], code['repo'], code['repo_id']), (50, self.base, 'main', 'acme/site', '7'))
        self.assertEqual(self.hub.said, [])  # building sends nothing
        found = self.propose(code=code, steps=['merge', 'start'])
        self.press(found)
        self.app.experiments_land()
        self.assertIn('landed', self.receipts(found))
        self.assertEqual(self.main('costs.md') + '\n', MADE)

    def test_no_code_when_anything_is_off(self):
        def ci(w):
            (w / '.github/workflows').mkdir(parents=True)
            (w / '.github/workflows/x.yml').write_text(MADE)
        for do in (lambda w: None, ci, lambda w: (w / 'costs.md').write_text('Something else'), lambda w: (w / 'costs.md').write_bytes(MADE.encode() + b'\0'),
                   lambda w: (w / 'costs.md').symlink_to('/etc/passwd'), lambda w: (w / 'costs.md').write_text(MADE * 90)):
            with self.subTest():
                self.assertEqual(self.made(do), (None, 50))
        self.assertEqual(self.made(lambda w: (w / 'costs.md').write_text(MADE), done=False), (None, 50))

    def test_files_with_keys_never_reach_the_model(self):
        key = 'gh' + 'p_' + 'a1B2' * 9
        # The whole tree is plain files at the top (Site.commit), so each is one kind of file that stays out
        out = {'.env': 'X=1\n', '.env.example': 'X=\n', '.npmrc': 'a\n', 'site.pem': 'a\n', 'site.crt': 'a\n', 'id_rsa': 'a\n', 'secrets.yml': 'a: b\n', 'app.js': f'const t="{key}"\n',
               'notes.md': 'api_key: ' + 'a1b2c3d4' * 4 + '\n'}
        self.base = self.commit({'index.md': '# Acme\n', 'tokens.css': ':root{--key-color:#123456}\n', 'keyboard.md': 'Press the return key.\n', **out})
        seen = []

        def do(w):
            seen.extend(sorted(p.name for p in w.iterdir()))
            (w / 'costs.md').write_text(MADE)
        code, _ = self.made(do)
        self.assertEqual(seen, ['index.md', 'keyboard.md', 'tokens.css'])
        self.assertNotIn('deleted', code['patch'])  # what stayed out stays as it is
        self.assertEqual(self.made(lambda w: [(w / 'costs.md').write_text(MADE), (w / 'notes.md').write_text('x')]), (None, 50))

    def test_the_repositorys_own_settings_do_not_reach_our_git(self):
        self.base = self.commit({'index.md': 'x\n', '.gitattributes': '*.md filter=evil diff=evil eol=crlf\n'})
        code, _ = self.made(lambda w: (w / 'costs.md').write_text(MADE))
        self.assertIn('+We charge 10 a month.', code['patch'])
        self.assertNotIn('\r', code['patch'])

    @unittest.skipIf(CANNOT, CANNOT)
    def test_the_whole_way_with_the_real_box(self):
        config = self.claude(f'cat index.md; ls /home /root 2>&1; printf %s {json.dumps(MADE)!r} | python3 -c "import sys,json;open(\'costs.md\',\'w\').write(json.loads(sys.stdin.read()))"')
        code, used = build.build(config, self.hub, 'main', PAGES, 'anthropic/claude-x')
        self.assertIn('Since', self.main('about.md'))
        self.assertIn('We make plans.', json.loads(Path(self.log).read_text())[3]['content'][0]['text'])
        self.assertEqual((used, sorted(code)), (12, sorted(repository.FIELDS)))
        self.assertIn('+++ b/costs.md', code['patch'])

    def test_the_goals_repository_and_budget(self):
        self.app.config['accounts'] = [*self.app.config['accounts'], {'id': 'github', 'service': 'github', 'boundary': 'work'}]
        found, job = {'change': PAGES, 'steps': ['start']}, {'choice': {'repo': 'acme/site'}}
        code = {'repo': 'acme/site', 'repo_id': '7', 'into': 'main', 'base': self.base, 'patch': 'x'}
        with mock.patch.object(build, 'build', return_value=(code, 9)) as built, mock.patch('machine.models.claude_print.ref', return_value='anthropic/claude-x'):
            self.assertTrue(self.app.goals_view()['builds'])
            self.assertEqual(self.app.experiment_code(job, found), ({**found, 'code': code, 'steps': ['merge', 'start']}, 9))
            self.assertEqual(self.app.experiment_code({'choice': {}}, found), (found, 0))
            built.return_value = (None, 9)
            self.assertEqual(self.app.experiment_code(job, found), (found, 9))
        with mock.patch('machine.models.claude_print.ref', return_value=None):
            self.assertFalse(self.app.goals_view()['builds'])
            self.assertEqual(self.app.experiment_code(job, found), (found, 0))

    def test_the_repository_is_chosen_in_the_goals_form(self):
        edit = lambda **more: self.app.goal_action('goal_change', {'op': 'edit', 'id': self.goal, 'text': 'Get named by AI assistants', 'area': 'work', 'experiments': 'normal', **more}, True)
        repo = lambda: self.app.goals_view()['items'][0]['experiments']['repo']
        edit(repo='')
        self.assertEqual(repo(), '')
        edit(repo='acme/site')
        self.assertEqual(repo(), 'acme/site')
        edit()
        self.assertEqual(repo(), 'acme/site')


if __name__ == '__main__':
    unittest.main()
