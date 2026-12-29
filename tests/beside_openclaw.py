"""The Machine beside a real OpenClaw, on a computer with nothing of either yet: `python3 tests/beside_openclaw.py` with `openclaw` installed,
as a normal user (the clean-install jobs in .github/workflows/ci.yml, on Ubuntu and on a Mac). Never on a computer with a Machine or an
OpenClaw of somebody's: it refuses there.

A person with their own OpenClaw installs the last release, and then this checkout comes in as the nightly update, with our own engine as the
default. The AI is a made-up one on this computer. Every step is tried, also after one that failed, so one run says all there is."""
import hashlib
import http.server
import json
import os
import plistlib
import re
import shutil
import sqlite3
import subprocess
import sys
import threading
import time
import traceback
import urllib.request
import uuid

sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from clean_install import DATA, ENV, HOME, MODEL, ROOT, Model  # noqa: E402
from machine import openclaw_gateway  # noqa: E402

RELEASE = 'release-20261228-1546'  # the last one before our engine is the default
APP, THEIRS = HOME / '.the-machine/app', HOME / '.openclaw/openclaw.json'
PORT, MAC = 18951, sys.platform == 'darwin'
NIGHT = {'ASSISTANT_QUIET_HOURS': f'{time.localtime().tm_hour}-{(time.localtime().tm_hour + 3) % 24}', 'ASSISTANT_SWAP_QUIET': '5'}
DAY = {'ASSISTANT_QUIET_HOURS': f'{(time.localtime().tm_hour + 6) % 24}-{(time.localtime().tm_hour + 7) % 24}'}
failed, signed = [], {}


class AI(Model):
    """Saves a to-do's result once it is given the tool for it, says one word to anything else, and refuses our engine when told to."""
    who, refuses, seen, told = [], False, [], []

    def do_GET(self):
        self.seen.append(self.headers.get('User-Agent', ''))
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        self.wfile.write(b'<title>Garden</title><h1>Tulips are open</h1>')

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        ours, text = 'the-machine' in self.headers.get('User-Agent', '').lower(), json.dumps(body)
        self.who.append((time.time(), ours))
        if ours and AI.refuses:
            return self.send_error(400)
        names = [tool.get('name') for tool in body.get('tools') or []]
        tool = next((name for name in names if re.split('__', name or '')[-1] == 'assistant_signals'), None)
        ids = re.findall(r'suggestion_id=(\w+), job_id=(\w+)', text)
        page = re.search(r'http://127\.0\.0\.1:\d+/garden', text)
        self.told.extend(str(item.get('output'))[:300] for item in body.get('input') or [] if page and isinstance(item, dict) and item.get('type') == 'function_call_output')
        if page and 'browser' in names and not any(item.get('type') == 'function_call' for item in body.get('input') or [] if isinstance(item, dict)):
            item = {'type': 'function_call', 'id': 'f', 'call_id': 'b' + uuid.uuid4().hex[:8], 'status': 'completed', 'name': 'browser', 'arguments': json.dumps({'action': 'open', 'url': page[0]})}
        elif ids and (tool or 'dispatch_action' in names) and 'Mind the tulips' not in text:
            args = {'action': 'prepare', 'args': {'suggestion_id': ids[-1][0], 'job_id': ids[-1][1], 'body': 'The sign says: Mind the tulips.', 'reply': 'Done.', 'outcome': 'done'}}
            item = {'type': 'function_call', 'id': 'f', 'call_id': 'c' + uuid.uuid4().hex[:8], 'status': 'completed', 'name': tool or 'dispatch_action',
                    'arguments': json.dumps(args if tool else {'id': 'assistant_signals', 'args': args})}
        else:
            item = {'type': 'message', 'id': 'm', 'role': 'assistant', 'status': 'completed', 'content': [{'type': 'output_text', 'text': 'Ready.', 'annotations': []}]}
        usage = {'input_tokens': 9, 'output_tokens': 2, 'total_tokens': 11, 'input_tokens_details': {'cached_tokens': 0}, 'output_tokens_details': {'reasoning_tokens': 0}}
        self.stream(item, usage)

    def stream(self, item, usage):
        events = [('response.created', {'response': {'id': 'r', 'status': 'in_progress'}}),
                  ('response.output_item.added', {'output_index': 0, 'item': {**item, 'status': 'in_progress', **({'arguments': ''} if 'arguments' in item else {'content': []})}}),
                  ('response.function_call_arguments.delta', {'output_index': 0, 'item_id': 'f', 'delta': item['arguments']}) if 'arguments' in item else
                  ('response.output_text.delta', {'output_index': 0, 'content_index': 0, 'item_id': 'm', 'delta': 'Ready.'}),
                  ('response.output_item.done', {'output_index': 0, 'item': item}),
                  ('response.completed', {'response': {'id': 'r', 'status': 'completed', 'model': MODEL, 'output': [item], 'usage': usage}})]
        out = ''.join(f'event: {kind}\ndata: {json.dumps({"type": kind, "sequence_number": n, **more})}\n\n' for n, (kind, more) in enumerate(events)).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.send_header('Content-Length', str(len(out)))
        self.end_headers()
        self.wfile.write(out)


def ran(*args, good=(0,), cwd=APP, **env):
    done = subprocess.run([str(a) for a in args], cwd=cwd, env={**ENV, **env}, capture_output=True, text=True, timeout=600)
    print((done.stdout + done.stderr)[-6000:], flush=True)
    assert done.returncode in good, f'{args} ended with {done.returncode}'
    return done.stdout + done.stderr


def step(words):
    def now(work):
        began = time.monotonic()
        print(f'\n######## {words}', flush=True)
        try:
            said = work()
        except Exception:  # noqa: BLE001 - the next steps still say something
            failed.append(words)
            said = traceback.format_exc()
        print(f'######## {"FAILED" if words in failed else "OK"} {words} ({time.monotonic() - began:.0f} s) {said or ""}', flush=True)
    return now


def call(path, body=None, wait=90, **headers):
    address = f'http://127.0.0.1:{json.loads((DATA / "config.json").read_text())["port"]}'
    request = urllib.request.Request(address + path, data=None if body is None else json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', **({} if body is None else {'Origin': address}), **headers})
    with urllib.request.urlopen(request, timeout=wait) as answer:
        return answer.read().decode(), answer.headers


def until(work, seconds, words):
    end = time.monotonic() + seconds
    while True:
        try:
            if found := work():
                return found
        except (OSError, sqlite3.Error):
            pass
        assert time.monotonic() < end, words
        time.sleep(1)


def act(name, **args):
    if not signed:
        until(lambda: call('/health'), 90, 'the service did not come up')
        link = ran('assistant', 'open', '--link')
        signed['Cookie'] = call('/open', {'secret': link.split('#')[1].split()[0]})[1]['Set-Cookie'].split(';')[0]
        signed['X-CSRF-Token'] = json.loads(call('/api/session', **signed)[0])['csrf']
    return json.loads(call('/api/action', {'action': name, 'args': args}, **signed)[0])


def restart():
    signed.clear()
    ran('assistant', 'service', 'restart')


def setting(**values):
    file = DATA / 'config.json'
    file.write_text(json.dumps({**json.loads(file.read_text()), **values}, indent=2))


def rows(sql, *values):
    with sqlite3.connect(f'file:{DATA}/events.sqlite?mode=ro', uri=True, timeout=20) as db:
        return db.execute(sql, values).fetchall()


def do_it(text='Write a line for the garden sign'):
    """A to-do's Do it to its end: (how it ended, its error, whose engine ran it)."""
    made = act('card_new', text=text, scope='personal', due=None, due_at=None, about=[], attach=[])
    act('decide', suggestion_id=made['id'], choice='accept', decision_id=uuid.uuid4().hex)
    end = until(lambda: next((r for r in rows('SELECT status,error,job_id FROM preparations WHERE suggestion_id=? ORDER BY rowid DESC LIMIT 1', made['id'])
                              if r[0] not in ('queued', 'starting', 'running')), None), 150, 'Do it never ended')
    return end[0], end[1], 'ours' if rows('SELECT 1 FROM runtime_runs WHERE id=?', end[2]) else 'OpenClaw'


def ask():
    began, question = time.time(), 'How do I snooze a to-do?'
    assert act('help_ask', question=question, messages=[{'role': 'user', 'content': question}])['answer'] == 'Ready.'
    return {('OpenClaw', 'ours')[ours] for at, ours in AI.who if at >= began}


def gateway():
    """What must stay the same: the Gateway's process, and what its owner wrote in openclaw.json."""
    shown = openclaw_gateway.show()
    if MAC:
        said = subprocess.run(['launchctl', 'print', f'gui/{os.getuid()}/{openclaw_gateway.AGENT}'], capture_output=True, text=True).stdout
        pid = re.search(r'^\s*pid = (\d+)', said, re.M)
    else:
        pid = re.search(r'MainPID=(\d+)', subprocess.run(['systemctl', '--user', 'show', openclaw_gateway.unit(), '-p', 'MainPID'], capture_output=True, text=True).stdout)
    return {'pid': pid and int(pid[1]), 'state': shown.get('ActiveState'), 'file': hashlib.sha256(THEIRS.read_bytes()).hexdigest()[:12]}


def main():
    assert not DATA.exists() and not THEIRS.exists() and shutil.which('openclaw'), 'not a clean computer with the openclaw program'
    os.environ.update(ENV)
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), AI)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    kept = {}

    @step('their own OpenClaw runs')
    def _():
        THEIRS.parent.mkdir(exist_ok=True)
        THEIRS.write_text(json.dumps({
            'gateway': {'mode': 'local', 'port': PORT, 'bind': 'loopback', 'auth': {'mode': 'token', 'token': 'made-up-token'}},
            **({} if MAC else {'browser': {'headless': True}}),  # no screen on that Linux
            'agents': {'defaults': {'model': {'primary': f'included/{MODEL}'}}},
            'models': {'providers': {'included': {'baseUrl': f'http://127.0.0.1:{server.server_port}/v1', 'api': 'openai-responses', 'apiKey': 'made-up-key-0123456789',
                                                  'models': [{'id': MODEL, 'name': MODEL, 'contextWindow': 200_000, 'maxTokens': 8000}]}}}}))
        ran('openclaw', 'gateway', 'install', cwd=HOME)
        ran('openclaw', 'gateway', 'start', cwd=HOME)
        until(lambda: openclaw_gateway.accepts(PORT) and not openclaw_gateway.starting({}), 120, 'the Gateway did not come up')
        return gateway()

    @step('the last release beside it')
    def _():
        APP.mkdir(parents=True)
        ran('git', 'init', '-q')
        ran('git', 'fetch', '-q', '--depth', '1', os.environ.get('RELEASE_FROM') or 'https://github.com/Salesflare/TheMachine.git', f'refs/tags/{RELEASE}:refs/tags/{RELEASE}')
        ran('git', 'checkout', '-q', RELEASE)
        ran('./install.sh', '--from-main', '--non-interactive')
        notes = HOME / 'notes'  # a source: without one there are no to-dos
        notes.mkdir()
        (notes / 'garden.md').write_text('Garden notes')
        setting(accounts=[{'id': 'obsidian-1', 'service': 'obsidian', 'scope': 'personal', 'boundary': 'personal:me', 'transport': 'local', 'path': str(notes), 'vault': str(notes)}])
        restart()
        return ask(), do_it()

    @step('the update by day, our engine the default: their Gateway and their settings are left alone')
    def _():
        kept.update(gateway())
        ran('git', 'fetch', '-q', '--depth', '1', '--update-shallow', ROOT, 'HEAD')
        ran('git', 'checkout', '-q', '--detach', 'FETCH_HEAD')
        with (APP / 'openclaw-plugin/index.ts').open('a') as bridge:
            bridge.write('// changed, so that it has to go in\n')
        setting(own_loop_first=True)
        ran('./install.sh', '--from-main', '--non-interactive', '--unattended', **DAY)
        signed.clear()
        assert gateway() == kept, (gateway(), kept)

    @step('Help and Do it run in our engine')
    def _():
        until(lambda: (DATA / 'skills-catalog.json').exists(), 240, "OpenClaw's list of skills was never read")
        assert ask() == {'ours'}
        end = do_it()
        assert end[0] == 'done' and end[2] == 'ours', end
        assert gateway() == kept, (gateway(), kept)

    @step('while the Gateway starts we know it, wait for it, and it lives')
    def _():
        going = subprocess.Popen(['openclaw', 'gateway', 'restart', '--force'], env=ENV)  # it ends when the Gateway is up
        until(lambda: openclaw_gateway.show().get('ActiveState') == 'active' and gateway()['pid'] not in (None, kept['pid']), 60, 'it never started again')
        now, early = gateway(), openclaw_gateway.starting({})
        ran('assistant', 'openclaw', 'status', good=(0, 1))
        waited = openclaw_gateway.wait({})
        assert openclaw_gateway.up(PORT) and not openclaw_gateway.starting({}), 'not ready after the wait'
        assert going.wait(120) == 0 and gateway()['pid'] == now['pid'], (now, gateway())
        assert early, 'it was starting and we did not see it'
        return f'waited {waited:.0f} s after status'

    @step('the new bridge by night')
    def _():
        before, was = json.loads(THEIRS.read_text()), gateway()['pid']
        said = until(lambda: next((s for s in [ran('./install.sh', '--from-main', '--non-interactive', '--unattended', **NIGHT)] if 'on a night when nothing' not in s), None), 300, 'the work never ended')
        assert 'started again with it' in said, 'the bridge did not go in'
        signed.clear()
        after = json.loads(THEIRS.read_text())
        assert gateway()['pid'] not in (None, was)
        for of in (before, after):
            of.pop('meta', None)  # OpenClaw's own note of when it wrote the file
        assert after == before, sorted(k for k in {*before, *after} if before.get(k) != after.get(k))
        assert do_it()[2] == 'ours'

    @step('two failures in our engine: OpenClaw does the to-dos, also after a restart')
    def _():
        AI.refuses = True
        first = [do_it() for _ in range(2)]
        then = do_it()
        restart()
        again = do_it()
        AI.refuses = False
        assert (then[0], then[2]) == (again[0], again[2]) == ('done', 'OpenClaw'), (first, then, again)
        return first, then, again

    @step('without OpenClaw, with a to-do in the browser, and back')
    def _():
        before = json.loads(THEIRS.read_text())
        for words in ('unused', 'back'):
            until(lambda said=words: 'Work is going on right now' not in ran('assistant', 'openclaw', said, '--yes', good=(0, 1)), 120, 'the work never ended')
            signed.clear()
            on = json.loads((DATA / 'config.json').read_text()).get('openclaw_off')
            assert (on == 'unused') == (words == 'unused'), on
            ask()
            if on:
                look = f'Look at http://127.0.0.1:{server.server_port}/garden in the browser and say what is open'
                start, end = time.time(), do_it(look)
                if not any('Chrome' in who for who in AI.seen):  # how slow is it here, or does it never start?
                    print('The browser said:', AI.told[:1], flush=True)
                    until(lambda: urllib.request.urlopen(f'http://127.0.0.1:{PORT + 11}/json/version', timeout=5).read(), 120, 'Chrome never answered')
                    print(f'Chrome answered within {time.time() - start:.0f} s of the press', flush=True)
                    print('A second to-do:', do_it(look), AI.seen, flush=True)
                    raise AssertionError('the first to-do had no browser')
                assert end[0] == 'done', end
        assert json.loads(THEIRS.read_text())['models'] == before['models']

    if MAC and shutil.which('claude'):
        @step('a Claude sign-in in the Keychain, read by a program that launchd starts')
        def _():
            login = {'claudeAiOauth': {'accessToken': 'sk-ant-oat01-made-up-' + 'a' * 60, 'refreshToken': 'sk-ant-ort01-made-up-' + 'b' * 60, 'expiresAt': int((time.time() + 8_640_000) * 1000),
                                       'scopes': ['user:inference', 'user:profile'], 'subscriptionType': 'max'}}
            ran('security', 'add-generic-password', '-U', '-a', os.environ['USER'], '-s', 'Claude Code-credentials', '-w', json.dumps(login))
            said, agent = HOME / 'keychain.out', HOME / 'Library/LaunchAgents/computer.themachine.try.plist'
            agent.write_bytes(plistlib.dumps({'Label': agent.stem, 'RunAtLoad': True, 'StandardOutPath': str(said), 'StandardErrorPath': str(said), 'EnvironmentVariables': {'PATH': ENV['PATH'], 'HOME': str(HOME)},
                                              'ProgramArguments': [shutil.which('claude'), 'auth', 'status', '--json']}))
            ran('launchctl', 'bootstrap', f'gui/{os.getuid()}', agent)
            until(lambda: said.exists() and '}' in said.read_text(), 40, 'no answer: a window may be asking')
            assert json.loads(said.read_text())['loggedIn'], said.read_text()

    began = time.time(), time.monotonic()
    if os.environ.get('MOVE_THE_CLOCK'):  # this whole computer's, so only where it is thrown away afterwards
        def later(hours):
            real = began[0] + time.monotonic() - began[1]
            subprocess.run(['sudo', 'date', '-s', f'@{real + hours * 3600:.0f}'], check=True)
            signed.clear()

        @step('two failures, a day with OpenClaw, one more failure, another day, and then our engine again')
        def _():
            subprocess.run('sudo systemctl stop chrony systemd-timesyncd; systemctl --user list-timers --all --no-pager | cat; systemctl --user stop "*.timer"', shell=True)  # the nightly update would bring another version
            said = []

            def failures():
                return rows("SELECT count(*) FROM runtime_runs WHERE kind='preparation' AND status='error'")[0][0]

            def one(words, *want):
                before, ended = failures(), do_it()  # a to-do that fails is tried again by itself, so one can fail here and end in OpenClaw
                said.append((words, ended, f'{failures() - before} failed here'))
                print(*said[-1], flush=True)
                assert not want or (ended[0], ended[2]) == want and failures() == before, said
                return failures() - before
            AI.refuses = True
            one('it fails')
            one('and again')
            AI.refuses = False
            one('at once', 'done', 'OpenClaw')
            later(23)
            one('after 23 hours', 'done', 'OpenClaw')
            later(25)
            AI.refuses = True
            assert one('after 25 hours, it fails again') == 1, said
            AI.refuses = False
            one('at once', 'done', 'OpenClaw')
            later(51)
            one('a day after that', 'done', 'ours')
            one('and the next', 'done', 'ours')
            restart()
            one('and after a restart', 'done', 'ours')
            return said

    ran('assistant', 'doctor', good=(0, 1))
    log = ran('assistant', 'service', 'logs', '-n', '3000', good=(0, 1))
    print('Traceback in the log' if 'Traceback' in log else 'No traceback in the log')
    if os.environ.get('MOVE_THE_CLOCK'):
        later(0)
    print(f'{len(failed)} failed: {"; ".join(failed)}' if failed else 'All of it went well.')
    return bool(failed)


if __name__ == '__main__':
    sys.exit(main())
