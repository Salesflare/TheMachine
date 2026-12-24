"""The Machine installed for real on a computer without OpenClaw: `python3 tests/clean_install.py` on a clean Ubuntu, as a normal user with
systemd of their own, or a clean Mac (the clean-install jobs in .github/workflows/ci.yml). Never on a computer with a Machine: it refuses there.

It installs this checkout, looks at what is there, answers Help and a to-do's Do it with a made-up model on this computer, installs
again as the nightly update does, and fails when anything names or makes something of OpenClaw's."""
import http.server
import json
import os
import shutil
import stat
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT, HOME = Path(__file__).resolve().parents[1], Path.home()
DATA = HOME / '.local/share/personal-assistant'
AI, WORKSPACE = DATA / 'ai', HOME / '.the-machine/workspace'
MODEL = 'gpt-6-luna'
ENV = {**{k: v for k, v in os.environ.items() if not k.startswith(('OPENCLAW_', 'ASSISTANT_'))}, 'PATH': f'{HOME}/.local/bin:{os.environ["PATH"]}',
       'XDG_RUNTIME_DIR': f'/run/user/{os.getuid()}', 'ASSISTANT_OWNER_NAME': 'Robin', 'ASSISTANT_TAILSCALE_OWNER': 'robin@northfold.example',
       'ASSISTANT_DASHBOARD_HOST': 'clean.example.ts.net', 'ASSISTANT_CONNECTORS': 'none', 'ASSISTANT_TIMEZONE': 'Europe/Brussels'}


def ran(*args, good=(0,)):
    done = subprocess.run([str(a) for a in args], cwd=ROOT, env=ENV, capture_output=True, text=True, timeout=600)
    said = done.stdout + done.stderr
    print(said, flush=True)
    assert done.returncode in good, f'{args} ended with {done.returncode}'
    assert 'openclaw' not in said.lower(), f'{args} names OpenClaw'
    return said


class Model(http.server.BaseHTTPRequestHandler):
    """Answers everything with one word, the way OpenAI does."""
    asked = []

    def log_message(self, *a):
        pass

    def do_POST(self):
        self.asked.append(json.loads(self.rfile.read(int(self.headers['Content-Length'])))['model'])
        item = {'type': 'message', 'id': 'm', 'role': 'assistant', 'status': 'completed', 'content': [{'type': 'output_text', 'text': 'Ready.', 'annotations': []}]}
        usage = {'input_tokens': 9, 'output_tokens': 2, 'total_tokens': 11, 'input_tokens_details': {'cached_tokens': 0}, 'output_tokens_details': {'reasoning_tokens': 0}}
        events = (('response.created', {'response': {'id': 'r', 'status': 'in_progress'}}),
                  ('response.output_item.added', {'output_index': 0, 'item': {**item, 'content': [], 'status': 'in_progress'}}),
                  ('response.output_text.delta', {'output_index': 0, 'content_index': 0, 'item_id': 'm', 'delta': 'Ready.'}),
                  ('response.output_item.done', {'output_index': 0, 'item': item}),
                  ('response.completed', {'response': {'id': 'r', 'status': 'completed', 'model': MODEL, 'output': [item], 'usage': usage}}))
        out = ''.join(f'event: {kind}\ndata: {json.dumps({"type": kind, "sequence_number": n, **more})}\n\n' for n, (kind, more) in enumerate(events)).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.send_header('Content-Length', str(len(out)))
        self.end_headers()
        self.wfile.write(out)


def main():
    assert not DATA.exists() and not (HOME / '.openclaw').exists() and not shutil.which('openclaw'), 'not a clean computer'
    ran('./install.sh', '--from-main', '--plan')
    ran('./install.sh', '--from-main', '--non-interactive')
    config = json.loads((DATA / 'config.json').read_text())
    assert config['openclaw_off'] == 'never', config['openclaw_off']
    for folder in (AI, WORKSPACE):
        assert stat.S_IMODE(folder.stat().st_mode) == 0o700, folder
    assert 'no AI chosen yet' in ran('assistant', 'doctor', good=(0, 1))

    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Model)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    (AI / 'included.key').write_text('made-up')
    (AI / 'settings.json').write_text(json.dumps({
        'models': {'providers': {'included': {'baseUrl': f'http://127.0.0.1:{server.server_port}/v1', 'api': 'openai-responses', 'models': [{'id': MODEL, 'name': MODEL}],
                                              'apiKey': {'source': 'file', 'provider': 'included', 'id': 'value'}}}},
        'secrets': {'providers': {'included': {'source': 'file', 'path': str(AI / 'included.key'), 'mode': 'singleValue'}}},
        'agents': {'defaults': {'model': f'included/{MODEL}'}}}))
    notes = HOME / 'notes'  # a source: without one there are no to-dos
    notes.mkdir()
    (notes / 'garden.md').write_text('Garden notes')
    config['accounts'] = [{'id': 'obsidian-1', 'service': 'obsidian', 'scope': 'personal', 'boundary': 'personal:me', 'transport': 'local', 'path': str(notes), 'vault': str(notes)}]
    (DATA / 'config.json').write_text(json.dumps(config, indent=2))
    ran('assistant', 'service', 'restart')
    address = f'http://127.0.0.1:{config["port"]}'

    def call(path, body=None, **headers):
        request = urllib.request.Request(address + path, data=None if body is None else json.dumps(body).encode(), headers={'Content-Type': 'application/json', **({} if body is None else {'Origin': address}), **headers})
        try:
            with urllib.request.urlopen(request, timeout=90) as answer:
                return answer.read().decode(), answer.headers
        except urllib.error.HTTPError as error:
            raise AssertionError(f'{path} {(body or {}).get("action", "")}: {error.code} {error.read()[:300]}') from None

    until = time.monotonic() + 60
    while True:
        try:
            call('/health')
            break
        except (OSError, urllib.error.URLError):
            assert time.monotonic() < until, 'the service did not come up'
            time.sleep(1)
    link = ran('assistant', 'open', '--link')
    signed = {'Cookie': call('/open', {'secret': link.split('#')[1].split()[0]})[1]['Set-Cookie'].split(';')[0]}
    signed['X-CSRF-Token'] = json.loads(call('/api/session', **signed)[0])['csrf']

    def act(name, **args):
        return json.loads(call('/api/action', {'action': name, 'args': args}, **signed)[0])
    question = 'How do I snooze a to-do?'
    assert act('help_ask', question=question, messages=[{'role': 'user', 'content': question}])['answer'] == 'Ready.'
    before = len(Model.asked)
    made = act('card_new', text='Write a line for the garden sign', scope='personal', due=None, due_at=None, about=[], attach=[])
    act('decide', suggestion_id=made['id'], choice='accept', decision_id='clean-1')
    until = time.monotonic() + 60
    while len(Model.asked) == before:
        assert time.monotonic() < until, 'Do it never reached the model'
        time.sleep(1)
    assert 'OpenClaw' not in call('/api/status', **signed)[0], 'the dashboard names OpenClaw'
    ran('./install.sh', '--from-main', '--non-interactive')
    assert not (HOME / '.openclaw').exists(), 'made a folder of OpenClaw\'s'
    log = subprocess.run(['assistant', 'service', 'logs', '-n', '2000'], env=ENV, capture_output=True, text=True).stdout
    assert log.strip(), 'the service keeps no log'
    assert 'Traceback' not in log, log[-4000:]
    print('A Machine without OpenClaw: installed, answered, started a to-do and updated.')


if __name__ == '__main__':
    sys.exit(main())
