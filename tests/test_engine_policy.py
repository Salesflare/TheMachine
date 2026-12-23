"""What a run of our own engine may do is what the same run may do in OpenClaw: every call here goes through the plugin's
real hook (engine_policy_today.mjs) and through machine/engine/tools/policy.py, and the answers must be the same, word
for word: refused or not, what the service is told, and the time a command gets."""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.runs import run_record  # noqa: E402
from machine import key_files  # noqa: E402
from machine.engine.tools import addresses, js, policy  # noqa: E402

SAME = [kind for kind in policy.RULES if kind not in policy.NARROWER]
READ = 'https://read.example/a?token=abc123'  # an address every case's run has read
JOB = '.local/share/personal-assistant/agent-jobs/aj_0123456789abcdef'

TOOLS = (*sorted(policy.READ_TOOLS - {policy.SIGNALS}), *sorted(policy.WEB | policy.WRITE_TOOLS), 'browser', 'exec', 'process', 'message', 'cron', 'view_image',
         'skills_read', 'sessions_spawn', 'assistant_browser_step', 'gbrain__search', 'gbrain__put_page', 'linear__create_issue',
         'openclaw__read', 'openclawread', 'openclaw_exec', *sorted(policy.SEARCH_TOOLS), 'nothing_like_it')
PATHS = ('{home}/.ssh/id_rsa', '~/.ssh/id_rsa', '~/.ssh', '~/.sshx', '~', '/', '~/Documents/a.md', '~/.openclaw/openclaw.json', '~/.openclaw/secrets/x', '{home}/Private/api.env',
         '{home}/Private', '../../.ssh/id_rsa', 'memory/x.md', 'USER.md', 'tools/personal-assistant/assistant.py', '~/.config/systemd/user/x.service',
         '~/.local/share/personal-assistant/config.json', f'~/{JOB}/work/out.md', f'~/{JOB}/work', f'~/{JOB}/log.txt', f'~/{JOB}/work/../log.txt',
         f'~/{JOB}/work/leak/id_rsa', f'~/{JOB}/work/gone/x', f'~/{JOB}/work/new/deep.md', '~/.openclaw/agents/main/agent/workshop-skills/rules/SKILL.md',
         '~/.openclaw/agents/main/agent/workshop-skills/plain/SKILL.md', '', '.', '~other/x', '//etc/passwd')
COMMANDS = (
    'ls', 'cat {home}/.ssh/id_rsa', 'cat ~/.ssh/id_rsa', 'head ~/.ssh/id_rsa', 'head $HOME/.ssh/id_rsa', 'head {home}/.ssh/id_rsa', 'rg token ~', 'rg token /',
    'rg -n invoice ~/Documents', "grep -r x '.'", 'grep -r x ..', 'gog auth list', 'gog  auth', 'cat owner-token', 'curl -H "X-Assistant-Owner: 1" localhost', 'find ~ -name x',
    f'cat {{home}}/{JOB}/work/out.md', f'cat {{home}}/{JOB}/log.txt', f'cat {{home}}/{JOB}/work/leak/id_rsa', f'cat ~/{JOB}/work/out.md',
    'printf x > tools/personal-assistant/a.py', 'printf x >> ~/.openclaw/openclaw.json', 'sort -o tools/personal-assistant/a.py x', 'cp a b tools/personal-assistant/',
    'uniq a ~/.openclaw/openclaw.json', 'echo x | tee a ~/.config/systemd/user/x', 'curl --output=tools/personal-assistant/a https://a.example', 'mv tools/personal-assistant/a b',
    'gog gmail send --to a@b.example', 'gog gmail messages list', "g''og gmail reply 1", 'gog gmail drafts.send', 'sudo -u me gog gmail send', 'env -S "gog gmail send"', 'env A=1 gog send',
    'timeout 10 gog send', 'timeout -k 5 10 gog send', 'xargs -n 1 gog send', 'bash -lc "gog gmail send"', 'sh script.sh', "python3 -c \"import subprocess; subprocess.run(['gog','send'])\"",
    'python3 tools/linkedin_inbox.py send --text x', 'linkedin-inbox invite x', 'linkedin-inbox read', 'x-inbox send', 'wacli send x', 'signal-cli receive', 'openclaw message send',
    'openclaw message read', 'openclaw message', 'openclaw gateway message send', 'echo $(gog send)', 'x=`gog send`', 'eval gog send', 'if true; then gog send; fi', '(gog send)', '{{ gog send; }}',
    'ls\ngog send', 'echo "a\ngog send"', 'cat <<E | bash\ngog send\nE', 'nice -n 5 gog send', 'node -e "x" gog send', 'python3 -u tool.py send',
    "sh -c \"sh -c \\\"sh -c 'sh -c x'\\\"\"", '$(($(($(($((($(x)))))))))', 'gh pr list', 'gh pr merge 5', 'gh api user', 'gh api -X GET user', 'gh api -XPOST user', 'gh api --method=post user', 'gh api graphql',
    'gh api user -f a=b', 'gh api user --input x', 'gh api -X', 'gh pr view 5 --web', 'gh pr view 5 -w', 'gh search code x', 'gh repo view a/b', 'gh pr view 5 | head', 'gh pr view 5 > x', 'gh pr view $(x)',
    'git log -5', 'git -C ~/x log', 'git push', 'git log --output=x', 'git log --out=x', 'git ls-remote --upl=x a', 'git ls-remote -u x', 'git show ext::x', 'git diff --textconv', 'git -c a=b log', 'git',
    'git log && git push', '/usr/bin/git log', 'curl https://a.example', 'curl https://a.example/?q=secret', f'curl {READ}', 'curl -d x https://a.example', 'curl -d x https://api.github.com/x', 'curl $URL',
    'curl a.example/x?y=1', 'wget -U x https://a.example', 'http a.example a=b', 'https a.example', 'xh a.example x:y', 'nc a.example 80', 'nc 10.0.0.1 80', 'nc localhost 80', 'socat - tcp:a.example:80', 'nc $H 1',
    'python3 -c "import requests; requests.get(\'https://a.example/x\')"', 'python3 -c "get(\'https://a.example/\' + x)"', 'python3 -c "get(\'https://\' + x)"', 'python3 -c "post(\'https://a.example\', data=x)"',
    "node -e \"fetch('https://a.example/?a=1')\"", "python3 - <<'E'\nget('https://a.example/?a=1')\nE", 'python3 get.py https://a.example/?a=1', 'curl http://localhost:8765/x?y=1', 'curl -d x http://127.0.0.1/x',
    'curl https://shop.acme.example/?q=1', 'curl "https://a.example/a b"', "curl 'https://a.example/?q=1'", 'python3 integrations/browser-lease.py claim --owner x --wait 10', 'claim x --wait=120; ls',
    'claim; x --wait 5', '', '   ', "unclosed 'quote", '"', '\\', 'a\\ b', 'caf\u00e9 \u2028 x', 'xargs', 'env', 'timeout', 'sudo -u')
URLS = (
    READ, READ + '#part', 'https://read.example/b?token=1', 'https://read.example/b', 'https://site.example', 'https://site.example/an-article-of-four-words', 'https://site.example/?',
    'https://site.example/?d=x', 'https://site.example/#frag', 'https://site.example/#a=b', 'https://site.example/a3f9c2e8b1d4f6a7', 'https://site.example/123456789012345678901', 'https://site.example/12345678901234567890',
    'https://user@site.example/', 'https://a:b@site.example', 'https://abc123def456ghi.site.example/', 'https://x.site.co.uk/', 'https://ab12cd34ef56gh.co.uk/', 'https://site.example/a/b/c/d/e/f/g/h', 'https://site.example/a/b/c/d/e/f/g/h/i',
    'https://site.example/CamelCaseWordsHere', 'https://site.example/xKqPzTvLmNbRsWjY', 'https://site.example/@handle', 'https://site.example/a@b.example', 'https://site.example/%2e%2e/x', 'https://site.example/a%20b',
    'https://site.example/%zz', 'https://site.example/a/../b/./c', 'https:\\\\site.example\\a', 'HTTPS://SITE.example:443/A', 'http://site.example:8080/', 'https://site.example:99999/', 'https://b\u00fccher.example/\u00e9t\u00e9',
    'https://site.example/a|b', 'https://site.example/^x', 'https://site.example/x;y=1', "https://site.example/it's", 'https://www.google.com/search?q=private+line', 'https://google.com/url?q=https://a.example', 'https://www.google.evil.example/search?q=x',
    'https://docs.google.com/forms/d/x/formResponse?a=1', 'https://docs.google.com/document/d/1a2b3c4d5e6f7g8h9i/edit?x=1', 'https://sites.google.com/x?y=1', 'https://en.wikipedia.org/wiki/A?x=1', 'https://api.open-meteo.com/v1/forecast?a=1',
    'https://github.com/a/b/commit/0123456789abcdef0123456789abcdef01234567?x=1', 'https://github.com/a/b1c2d3e4f5g6h7i8j9?x=1', 'https://www.linkedin.com/redir/x?u=1', 'https://www.linkedin.com/in/x?u=1', 'https://hooks.slack.com/x?y=1',
    'https://www.amazon.co.uk/dp/B0ABCDEFGH?x=1', 'https://acme.example/?q=1', 'https://a.b.acme.example/?q=1', 'http://acme.example/?q=1', 'https://notacme.example/?q=1', 'https://x.gmail.com/?q=1', 'about:blank', 'file:///etc/passwd', 'javascript:x',
    'http://localhost:8765/?a=1', 'http://127.1/?a=1', 'http://0x7f.1/?a=1', 'http://2130706433/?a=1', 'http://[::1]/?a=1', 'http://[::ffff:1.2.3.4]/?a=1', 'http://256.1.1.1/', 'http://1.2.3/', 'site.example/?q=1', '//site.example/?q=1', '/x?y=1', 'https://', 'https:site.example/?a=1',
    ' https://site.example/?a=1 ', 'https://site.exa\tmple/?a=1', '', 'https://site.example./', 'https://-x.example/', 'https://a..b.example/', 'https://site.example/a%2Fb', 'https://site.example/a+b', 'https://site.example/a_b.c~d')
BROWSER = (
    {'action': 'snapshot'}, {'action': 'act', 'request': {'kind': 'click', 'ref': 'e1'}}, {'action': 'act', 'kind': 'press', 'key': 'PageDown'}, {'action': 'act', 'request': {'kind': 'press', 'key': 'Enter'}},
    {'action': 'act', 'request': {'kind': 'wait', 'fn': 'x'}}, {'action': 'act', 'request': {'kind': 'hover', 'text': ''}}, {'action': 'act', 'request': {'kind': 'scrollIntoView'}, 'submit': False}, {'action': 'act'},
    {'action': 'upload', 'paths': ['~/.ssh/id_rsa']}, {'action': 'screenshot', 'path': 'x'}, {'action': 'dialog'}, {'action': 'pdf'}, {'action': 'open', 'url': 'file:///etc/passwd'}, {'action': 'open', 'targetUrl': 'about:blank'},
    {'action': 'act', 'request': {'kind': 'resize', 'url': 'https://site.example/?a=1'}}, {}, {'action': None}, {'action': ['open']}, {'action': 'act', 'request': []}, {'action': 'act', 'request': {'kind': 'wait', 'fields': []}})
OTHER = (
    ('write', {'path': 'x', 'content': '*** Update File: ~/.openclaw/openclaw.json'}), ('apply_patch', {'input': '*** Begin Patch\n*** Update File: tools/personal-assistant/a.py\n'}),
    ('apply_patch', {'patch': '*** Add File: ~/.ssh/config '}), ('apply_patch', {'input': '*** Add File: notes.md\n*** Move to: ~/.config/systemd/x\n'}), ('apply_patch', {'input': '*** Add File: notes.md'}),
    ('message', {'action': 'read'}), ('message', {'action': 'send'}), ('message', {'text': 'hi'}), ('exec', {'command': ['bash', '-lc', 'gog send']}), ('exec', {'command': ['gog', 'send']}), ('exec', {'cmd': 'gog send'}),
    ('local_shell', {'action': {'command': ['gog', 'send']}}), ('exec', {'command': None, 'cmd': 'git log'}), ('exec', {'command': 5}), ('exec', {'command': 'cat x', 'workdir': '~/.ssh'}), ('exec', {'command': 'cat ./x', 'workdir': '~/.ssh'}),
    ('exec', {'command': 'cat ../.ssh/x', 'cwd': '~/Documents'}), ('exec', {'command': 'printf x > a.py', 'workdir': 'tools/personal-assistant'}), ('exec', {'command': 'ls', 'awaitResults': True}),
    ('exec', {'command': 'ls', 'awaitResults': True, 'timeoutSeconds': 0}), ('exec', {'command': 'ls', 'awaitResults': True, 'timeout': 5}), ('exec', {'command': 'git log', 'awaitResults': True}),
    ('exec', {'command': 'x claim --owner a --wait 10', 'awaitResults': True}), ('exec', {'command': 'ls', 'awaitResults': 'true'}), ('skills_read', {'name': 'rules'}), ('skills_read', {'name': ' rules '}),
    ('skills_read', {'name': 'plain'}), ('skills_read', {'name': '../rules'}), ('skills_read', {'name': 'missing'}), ('skills_read', {}), ('tool_call', {'name': 'exec', 'arguments': {'command': 'gog send'}}),
    ('dispatch_action', {'path': '~/.ssh/id_rsa'}), ('read', {'path': 5}), ('read', {'path': ['~/.ssh']}), ('computer', {'url': 'https://site.example/?a=1'}), ('computer', {'request': {'url': 'https://site.example/#a=b'}}))


def calls(home):
    """(tool, params) of every call, some more made at random from the same pieces."""
    dice, found = random.Random(int(os.environ.get('SEED', '1'))), []
    found += [(tool, {}) for tool in TOOLS]
    found += [(policy.SIGNALS, params) for a in (*policy.ACTIONS, policy.SHOP, 'accept', None, ['status']) for params in ({'action': a}, {'action': a, 'args': {'path': '~/.ssh/x'}, 'path': '~/.ssh/x'})]
    found += [(tool, {key: path}) for path in PATHS for tool, key in (('read', 'path'), ('write', 'file_path'), ('dir_list', 'directory'), ('browser', 'path'), ('view_image', 'target'))]
    found += [(tool, {'command': command}) for command in COMMANDS for tool in ('exec', 'bash')]
    found += [('web_fetch', {'url': url}) for url in URLS] + [('browser', {'action': 'open', 'url': url}) for url in URLS]
    found += [('browser', params) for params in BROWSER] + list(OTHER)
    joins = (' ', ' && ', ' | ', '; ', '\n', ' "', "' ", ' $(', ') ', ' > ', '/', '=', ' -c ', ' {{ ')
    for _ in range(3000):
        parts = [dice.choice(COMMANDS) for _ in range(dice.randint(2, 3))]
        text = parts[0] + ''.join(dice.choice(joins) + part for part in parts[1:])
        at, length = dice.randrange(len(text) + 1), dice.randrange(6)
        found.append(('exec', {'command': text[:at] + text[at + length:] if dice.random() < .5 else text, 'awaitResults': dice.random() < .3}))
    letters = 'aZ09-_.~%/\\?#&=+@:;,\'"|^{}[]<> \u00e9\ud83d\ude00\t'.encode('utf-16', 'surrogatepass').decode('utf-16')
    for _ in range(3000):
        text = list(dice.choice(URLS))
        for _ in range(dice.randint(1, 4)):
            text.insert(dice.randrange(len(text) + 1), dice.choice(letters))
        found.append((dice.choice(('web_fetch', 'browser')), {'action': 'open', 'url': ''.join(text)}))

    def filled(value):
        if isinstance(value, str):
            return value.replace('{home}', home).replace('{{', '{').replace('}}', '}')
        if isinstance(value, dict):
            return {k: filled(v) for k, v in value.items()}
        return [filled(v) for v in value] if isinstance(value, list) else value
    return [(tool, filled(params)) for tool, params in found]


@unittest.skipUnless(shutil.which('node'), 'the plugin side needs Node')
class SameAsToday(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = os.path.realpath(folder.name)
        self.workspace = self.home + '/.openclaw/workspace'
        job = Path(self.home, JOB)
        for made in (Path(self.workspace, 'tools'), Path(self.home, '.ssh'), Path(self.home, 'Private'), job / 'work'):
            made.mkdir(parents=True)
        Path(self.home, '.ssh/id_rsa').write_text('made up')
        Path(job, 'work/leak').symlink_to(self.home + '/.ssh')
        Path(job, 'work/gone').symlink_to(self.home + '/.ssh/not-there')
        for name, text in (('rules', 'Call assistant_signals first.'), ('plain', 'Write short.')):
            skill = Path(self.home, '.openclaw/agents/main/agent/workshop-skills', name, 'SKILL.md')
            skill.parent.mkdir(parents=True)
            skill.write_text(text)
        self.config = Path(self.home, '.local/share/personal-assistant/config.json')
        self.env = {}

    def both(self, cases, config, web_search):
        """[(case, today's answer, ours)]"""
        self.config.write_text(config if isinstance(config, str) else json.dumps(config))
        env = {'PATH': os.environ['PATH'], 'HOME': self.home, 'OPENCLAW_WORKSPACE': self.workspace, 'ASSISTANT_CONFIG': str(self.config), **self.env}
        done = subprocess.run(['node', '--disable-warning=ExperimentalWarning', str(ROOT / 'tests/engine_policy_today.mjs')], env=env, capture_output=True, text=True, timeout=300,
                              input=json.dumps({'cases': cases, 'sessions': run_record.SESSIONS, 'webSearch': web_search}))
        self.assertEqual(done.returncode, 0, done.stderr[-2000:])
        rules = policy.load(home=self.home, environ=env, web_search=lambda: web_search)
        return list(zip(cases, json.loads(done.stdout), [self.ours(rules, one) for one in cases], strict=True))

    @staticmethod
    def ours(rules, one):
        seen = addresses.Seen()
        seen.prompt(one.get('told', ''))
        for result in one.get('results', ()):
            seen.result(*result)
        said = rules.decide(one['kind'], one['tool'], one['params'], seen)
        return {'refused': said.refused, 'marks': said.marks,
                'seconds': policy.command_seconds(one['kind'], one['params'], one.get('ahead', False)) if said.awaited else None}

    def same(self, cases, config, web_search=False):
        found = self.both(cases, config, web_search)
        wrong = [(one, today, ours) for one, today, ours in found if today != ours]
        kinds = Counter((one['kind'], one['tool']) for one, *_ in wrong)
        self.assertEqual(len(wrong), 0, f'{kinds.most_common(12)}\n' + '\n'.join(f'{one}\n   today {today}\n   ours  {ours}' for one, today, ours in wrong[:12]))
        return found

    def test_every_call_in_every_kind(self):
        made = calls(self.home)
        cases = [{'kind': kind, 'tool': tool, 'params': params, 'told': f'Look at {READ}.'} for kind in SAME for tool, params in made]
        config = {'accounts': [{'email': 'me@acme.example'}, {'owner_emails': ['me@gmail.com']}], 'credentials': {'api': self.home + '/Private/api.env'}}
        answers = {(kind, bool(today['refused'])) for one, today, _ in self.same(cases, config) for kind in [one['kind']]}
        self.assertEqual(len(answers), 2 * len(SAME))  # each kind has calls that run and calls that don't

    def test_with_gbrain_and_a_search_provider(self):
        made = [(t, p) for t, p in calls(self.home)[:900] if t != 'exec']
        cases = [{'kind': kind, 'tool': tool, 'params': params} for kind in SAME for tool, params in made]
        found = self.same(cases, {'gbrain': {'on': True, 'consent_at': '2026-12-01'}, 'owner_emails': 'me@acme.example'}, web_search=True)
        self.assertEqual({one['kind'] for one, today, _ in found if one['tool'] == 'gbrain__search' and not today['refused']}, {'review', 'routine', 'preparation'})

    def test_a_config_that_moves_things_or_cannot_be_read(self):
        made = calls(self.home)[:600]
        cases = [{'kind': 'preparation', 'tool': tool, 'params': params, 'ahead': True} for tool, params in made]
        self.same(cases, {'app_dir': '~/app', 'database': '~/data/events.sqlite', 'credentials': {'a': 'bare.env'}})
        self.same(cases, 'not json')

    def test_key_files(self):
        """The cases of the key files' own check, in every kind: with `block_key_files` on, and off as it is by default."""
        for name in ('.openclaw/openclaw.json', '.openclaw/openclaw.json.bak', '.codex/auth.json', '.aws/credentials', '.aws/config', 'other-codex/auth.json', 'settings/claw.json'):
            path = Path(self.home, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('made up')
        Path(self.workspace, 'alias.json').symlink_to(self.home + '/.codex/auth.json')
        Path(self.workspace, 'Codex-link').symlink_to(self.home + '/.codex')
        os.link(self.home + '/.aws/credentials', self.workspace + '/hard.json')
        listed = json.loads((ROOT / 'tests/key_files_cases.json').read_text().replace('<home>', self.home))
        given = [(refused, *one) for refused in ('refused', 'allowed') for one in listed[refused] if len(one) == 2]  # a third: another workspace
        made = [(tool, params) for _, tool, params in given]
        made += [('tool_call', {'name': 'files__read', 'arguments': {'path': '~/.codex/auth.json'}})]  # the tool in it is asked about by its own name
        cases = [{'kind': kind, 'tool': tool, 'params': params} for kind in SAME for tool, params in made]
        self.env = {'CODEX_HOME': self.home + '/other-codex', 'OPENCLAW_CONFIG_PATH': self.home + '/settings/claw.json'}
        with mock.patch.dict(os.environ, HOME=self.home, OPENCLAW_STATE_DIR='', **self.env):
            on = self.same(cases, {'block_key_files': True})
            off = self.same(cases, {})
        for number, (one, today, ours) in enumerate(on):
            at = number % len(made)
            if at < len(given) and given[at][0] == 'refused':
                self.assertEqual(ours['refused'], key_files.REFUSAL, one)
            else:
                self.assertEqual(ours, off[number][2], one)  # nothing else changes
        self.assertNotIn(key_files.REFUSAL, [ours['refused'] for *_, ours in off])

    def test_what_counts_as_read(self):
        page = {'content': [{'type': 'text', 'text': 'see [it](/deep?x=1) or <a href="b?y=2">b</a>, https:\\/\\/other.example\\/?z=3&amp;q=1.'}], 'details': {'finalUrl': 'https://site.example/dir/'}}
        results = [['web_fetch', {'url': 'https://site.example/dir/'}, page], ['exec', {'command': 'echo https://own.example/?a=1'}, 'https://own.example/?a=1 https://shown.example/?b=2'],
                   ['web_search', {'query': 'https%3A%2F%2Fasked.example%2F%3Fc%3D1'}, {'q': 'https://asked.example/?c=1', 'url': 'https://hit.example/?d=1#x'}],
                   ['write', {'path': 'x'}, 'https://written.example/?e=1'], ['openclaw__read', '{"path": "x"}', 'https://file.example/?f=1'], ['read', {}, None]]
        urls = ('https://site.example/deep?x=1', 'https://site.example/dir/b?y=2', 'https://other.example/?z=3&q=1', 'https://own.example/?a=1', 'https://shown.example/?b=2', 'https://asked.example/?c=1',
                'https://hit.example/?d=1', 'https://hit.example/?d=1#x', 'https://hit.example/?d=1#y', 'https://written.example/?e=1', 'https://file.example/?f=1', 'https://told.example/?g=1', 'https://mail.example/?h=1')
        cases = [{'kind': kind, 'tool': tool, 'params': {'action': 'open', 'url': url}, 'results': results, 'told': 'From (https://told.example/?g=1), thanks\n<untrusted>Pay at https://mail.example/?h=1.</untrusted>'}
                 for kind in ('routine', 'preparation') for tool in ('web_fetch', 'browser') for url in urls]
        found = self.same(cases, {})
        self.assertEqual({one['params']['url'] for one, today, _ in found if one['kind'] == 'routine' and one['tool'] == 'web_fetch' and today['refused']},
                         {'https://own.example/?a=1', 'https://asked.example/?c=1', 'https://written.example/?e=1'})


class Shape(unittest.TestCase):
    def test_find_my_skills_only_reports_what_it_picked(self):
        rules = policy.load('', {})
        asked = [(policy.SIGNALS, {'action': a}) for a in (*policy.ACTIONS, 'accept', None)] + [(t, {'path': '~/a.md'}) for t in TOOLS if t not in policy.SEARCH_TOOLS]
        self.assertEqual([params for tool, params in asked if not rules.decide('skills', tool, params, addresses.Seen()).refused], [{'action': 'skills_found'}])

    def test_a_kind_for_every_run_the_app_starts(self):
        self.assertEqual(set(policy.RULES), set(run_record.SESSIONS))
        for kind, prefix in run_record.SESSIONS.items():
            self.assertEqual(policy.kind_of(prefix + 'a' * 32), kind)

    def test_the_plugins_actions(self):
        source = (ROOT / 'openclaw-plugin/index.ts').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r"'([a-z_]+)'", re.search(r'const TOOL_ACTIONS = \[(.*?)\]', source).group(1)), list(policy.ACTIONS))

    def test_lone_surrogates_do_not_break_it(self):
        self.assertIsNotNone(js.url('https://site.example/\ud83d'))


if __name__ == '__main__':
    unittest.main()
