"""Hand to Claude Code / Hand to Codex (machine/agents/jobs.py): with stand-in `claude` and `codex` commands that do what the
real ones do (a background session with `claude agents --json`, the Codex app server's JSON-RPC, and the plain
stream-json / exec --json runs they fall back to). No real CLI, no network."""
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import stat
import sys
import tempfile
import textwrap
import threading
import time
import unittest
from unittest.mock import patch

from machine.agents import jobs as agent_jobs
import test_ux as ux
import machine.actions as machine_actions
import machine.app.action_runs as machine_app_action_runs
import machine.cards as machine_cards
import machine.main as machine_main
from machine.store import todo_context

FAKE_CLAUDE = r"""#!PYTHON
import datetime, json, os, signal, sys, time, uuid
from pathlib import Path
args = sys.argv[1:]
home = Path(os.environ['HOME'])
states = home / 'fake-claude'
states.mkdir(exist_ok=True)
def log(**more):
    open(os.environ['AJ_LOG'], 'a').write(json.dumps({'tool': 'claude', 'args': args, 'cwd': os.getcwd(), 'config_dir': os.environ.get('CLAUDE_CONFIG_DIR'), **more}) + '\n')
def save(f, state):  # whole or not at all, so `claude agents` never reads half a state
    part = f.with_name(f'{f.name}.{os.getpid()}.part')
    part.write_text(json.dumps(state))
    os.replace(part, f)
if args[:1] == ['agents']:
    print(json.dumps([json.loads(f.read_text()) for f in sorted(states.glob('*.json'))]))
    sys.exit(0)
if args[:1] == ['stop']:
    log()
    f = states / (args[1] + '.json')
    state = json.loads(f.read_text())
    state['state'] = 'stopped'
    save(f, state)
    try:
        os.kill(state['pid'], signal.SIGTERM)
    except ProcessLookupError:
        pass
    sys.exit(0)
if '--bg' in args:
    prompt = args[args.index('--') + 1]
    log(prompt=prompt)
    if os.environ.get('AJ_UNTRUSTED'):
        print('Workspace not trusted. Run `claude` in ' + os.getcwd() + ' once and accept the trust prompt, then retry.')
        sys.exit(1)
    session = args[args.index('--resume') + 1] if '--resume' in args else str(uuid.uuid4())
    short = session[:8]
    name = args[args.index('--name') + 1] if '--name' in args else 'resumed'
    f = states / (short + '.json')
    def put(**state):
        save(f, {'id': short, 'kind': 'background', 'sessionId': session, 'name': name, 'cwd': os.getcwd(), 'pid': os.getpid(), **state})
    # Like the real CLI, it says "backgrounded" only once `claude agents` lists the session as working (a fixed sleep
    # here let a busy test machine list it before the session was there, or still as the last turn left it)
    listed, tell = os.pipe()
    if os.fork():
        os.close(tell)
        os.read(listed, 1)
        print('backgrounded · ' + short + ' · ' + name)
        sys.exit(0)
    os.close(listed)
    os.setsid()
    devnull = os.open(os.devnull, os.O_RDWR)
    for fd in (0, 1, 2):
        os.dup2(devnull, fd)
    put(state='working', detail='Writing summary.md')
    os.write(tell, b'1')
    os.close(tell)
    if 'sleep' in prompt:
        time.sleep(60)
    if 'fail' in prompt:
        put(state='failed', detail='It broke')
        sys.exit(0)
    if 'needs you' in prompt:
        put(state='blocked', detail='Allow Bash?')
        time.sleep(0.5)
    time.sleep(0.2)
    open('summary.md', 'w').write('Summary of the card\n' + ('More\n' if '--resume' in args else ''))
    if 'draft' in prompt:
        open('draft.md', 'w').write('Hi Sam,\n\nHere are the numbers.\n')
    project = Path(os.environ.get('CLAUDE_CONFIG_DIR') or home / '.claude') / 'projects' / '-job'
    project.mkdir(parents=True, exist_ok=True)
    at = datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00', 'Z')
    with open(project / (session + '.jsonl'), 'a') as t:
        t.write(json.dumps({'type': 'user', 'timestamp': at, 'message': {'content': prompt}}) + '\n')
        t.write(json.dumps({'type': 'assistant', 'timestamp': at, 'message': {'content': [{'type': 'text', 'text': 'Wrote [summary.md](' + os.getcwd() + '/summary.md). See https://example.com/x'}]}}) + '\n')
    put(state='done', detail='wrote summary.md')
    sys.exit(0)
if '--cloud' in args:  # a message to an existing cloud session: queued there, nothing comes back here
    log(prompt=args[args.index('-p') + 1])
    print('Sent to ' + args[args.index('--cloud') + 1])
    sys.exit(0)
prompt = sys.stdin.read()
log(prompt=prompt)
if 'sleep' in prompt:
    time.sleep(60)
session = args[args.index('--resume') + 1] if '--resume' in args else 'sess-1'
print(json.dumps({'type': 'system', 'subtype': 'init', 'session_id': session}), flush=True)
print(json.dumps({'type': 'assistant', 'message': {'content': [{'type': 'tool_use', 'name': 'Write', 'input': {'file_path': os.getcwd() + '/summary.md'}}]}, 'session_id': session}), flush=True)
if 'fail' in prompt:
    print(json.dumps({'type': 'result', 'subtype': 'error_during_execution', 'is_error': True, 'result': 'It broke', 'session_id': session}))
    sys.exit(1)
open('summary.md', 'w').write('Summary of the card\n' + ('More\n' if '--resume' in args else ''))
print(json.dumps({'type': 'result', 'subtype': 'success', 'is_error': False, 'result': 'Wrote summary.md. See https://example.com/x', 'session_id': session}))
"""
THREAD = '01a16539-9d4a-7d83-9620-9203de5acb75'
FORK = '01a16590-3629-7943-9fcb-56c1b3647f45'
FAKE_CODEX = r"""#!PYTHON
import json, os, sys, time
from pathlib import Path
args = sys.argv[1:]
def log(**more):
    open(os.environ['AJ_LOG'], 'a').write(json.dumps({'tool': 'codex', 'args': args, 'cwd': os.getcwd(), **more}) + '\n')
# The Codex app's queue for a thread it has open (`codex queue`): the app runs the message next in that thread, which
# another app server reads with thread/turns/list (as `interrupted` without completedAt until it ends).
queue = Path(os.environ['HOME']) / 'codex-queue.json'
def put_queue(q):  # whole or not at all: an app server still polling never reads it half written
    part = queue.with_name(queue.name + '.' + str(os.getpid()))
    part.write_text(json.dumps(q))
    os.replace(part, queue)
if args[:1] == ['queue']:
    if os.environ.get('AJ_NO_QUEUE'):
        sys.stderr.write("error: unrecognized subcommand 'queue'\n")
        sys.exit(2)
    log(thread=args[args.index('--thread') + 1], message=args[args.index('--message') + 1])
    put_queue({'thread': args[args.index('--thread') + 1], 'text': args[args.index('--message') + 1], 'reads': 0})
    print('Queued message for thread ' + args[args.index('--thread') + 1] + '.')
    sys.exit(0)
def app_turns(thread):
    base = {'id': 't0', 'status': 'completed', 'completedAt': 1, 'items': [{'type': 'agentMessage', 'text': 'Wrote out.txt.'}]}
    if not queue.exists():
        return [base]
    q = json.loads(queue.read_text())
    q['reads'] += 1
    put_queue(q)
    mine = {'id': 'tq', 'status': 'interrupted', 'completedAt': None, 'items': [{'type': 'userMessage', 'content': [{'type': 'text', 'text': q['text']}]}]}
    if q['reads'] >= 2 and 'hang' not in q['text']:
        mine['items'].append({'type': 'commandExecution', 'command': 'printf more > out.txt'})
    if q['reads'] >= 3 and 'hang' not in q['text']:
        mine['items'].append({'type': 'agentMessage', 'text': 'Changed it in the Codex app.'})
        mine.update(status='completed', completedAt=2)
    return [mine, base]
if args[:1] == ['app-server']:
    if os.environ.get('AJ_NO_APPSERVER'):
        sys.exit(2)
    out = lambda m: (sys.stdout.write(json.dumps(m) + '\n'), sys.stdout.flush())
    calls = []
    for line in sys.stdin:
        m = json.loads(line)
        if 'method' not in m:
            calls.append({'answer': m.get('result')})
            continue
        calls.append({'method': m['method'], 'params': m.get('params')})
        if 'id' not in m:
            continue
        method, params = m['method'], m.get('params') or {}
        if method == 'thread/start':
            out({'id': m['id'], 'result': {'thread': {'id': 'THREAD'}}})
        elif method == 'thread/resume' and os.environ.get('AJ_GONE'):  # its rollout was removed
            out({'id': m['id'], 'error': {'code': -32600, 'message': 'no rollout found for thread id ' + params['threadId']}})
        elif method == 'thread/resume' and os.environ.get('AJ_WRITER'):  # open in the Codex app
            out({'id': m['id'], 'error': {'code': -32600, 'message': 'thread ' + params['threadId'] + ' already has an active writer'}})
        elif method == 'thread/fork' and os.environ.get('AJ_WRITER') == 'nofork':
            out({'id': m['id'], 'error': {'code': -32600, 'message': 'no'}})
        elif method == 'thread/fork':
            out({'id': m['id'], 'result': {'thread': {'id': 'FORK_ID'}}})
        elif method == 'thread/turns/list':
            out({'id': m['id'], 'result': {'data': app_turns(params['threadId'])[:params.get('limit') or 5]}})
            log(calls=calls)
        elif method == 'thread/resume':
            out({'id': m['id'], 'result': {'thread': {'id': params['threadId']}}})
        elif method == 'turn/start':
            prompt = params['input'][0]['text']
            out({'id': m['id'], 'result': {'turn': {'id': 't1', 'status': 'inProgress'}}})
            if 'hang' in prompt:  # Codex says nothing more
                log(calls=calls)
                time.sleep(30)
            if 'busy' in prompt:  # it keeps working, saying so, for longer than the time it may do nothing
                for _ in range(int(os.environ.get('AJ_BUSY_STEPS') or 12)):
                    out({'method': 'item/agentMessage/delta', 'params': {'delta': '.'}})
                    time.sleep(0.15)
            if 'approve' in prompt:
                out({'id': 99, 'method': 'item/commandExecution/requestApproval', 'params': {'command': 'rm -rf x'}})
                calls.append({'answer': json.loads(sys.stdin.readline()).get('result')})
            out({'method': 'item/started', 'params': {'item': {'type': 'commandExecution', 'command': 'printf hi > out.txt'}}})
            open('out.txt', 'w').write('hi')
            out({'method': 'item/completed', 'params': {'item': {'type': 'agentMessage', 'text': 'Wrote out.txt.'}}})
            out({'method': 'turn/completed', 'params': {'turn': {'id': 't1', 'status': 'failed' if 'fail' in prompt else 'completed', 'error': {'message': 'It broke'} if 'fail' in prompt else None}}})
            log(calls=calls)
        else:
            out({'id': m['id'], 'result': {}})
    sys.exit(0)
TASK = 'task_e_0123456789abcdef0123456789abcdef'
if args[:2] == ['cloud', 'exec']:
    log(prompt=args[-1])
    print('Submitted ' + TASK + '\nhttps://chatgpt.com/codex/tasks/' + TASK)
    sys.exit(0)
if args[:2] == ['cloud', 'list']:
    print(json.dumps({'tasks': [{'id': TASK, 'status': 'ready', 'title': 'Fix the typo', 'environment_id': args[args.index('--env') + 1]}], 'cursor': None}))
    sys.exit(0)
if args[:2] == ['cloud', 'diff']:
    print('diff --git a/README.md b/README.md\n--- a/README.md\n+++ b/README.md\n@@ -1 +1 @@\n-teh\n+the')
    sys.exit(0)
prompt = sys.stdin.read()
log(prompt=prompt)
thread = args[args.index('resume') + 2] if 'resume' in args else 'thread-1'
print(json.dumps({'type': 'thread.started', 'thread_id': thread}), flush=True)
print(json.dumps({'type': 'item.started', 'item': {'type': 'command_execution', 'command': 'printf hi > out.txt'}}), flush=True)
open('out.txt', 'w').write('hi')
print(json.dumps({'type': 'item.completed', 'item': {'type': 'agent_message', 'text': 'Wrote out.txt.'}}), flush=True)
print(json.dumps({'type': 'turn.completed', 'usage': {}}))
""".replace('FORK_ID', FORK).replace('THREAD', THREAD)

FAKE_SYSTEMD_RUN = r"""#!PYTHON
import json, os, sys
args = sys.argv[1:]
open(os.environ['AJ_LOG'], 'a').write(json.dumps({'tool': 'systemd-run', 'args': args}) + '\n')
out = next(a.split('append:', 1)[1] for a in args if a.startswith('--property=StandardOutput=append:'))
open(out, 'a').write('codex app-server (WebSockets)\n  listening on: ws://127.0.0.1:' + os.environ['AJ_WS_PORT'] + '\n')
"""
FAKE_SYSTEMCTL = r"""#!PYTHON
import json, os, sys
args = sys.argv[1:]
open(os.environ['AJ_LOG'], 'a').write(json.dumps({'tool': 'systemctl', 'args': args}) + '\n')
if 'show' in args:
    print('NoNewPrivileges=yes\nPrivateTmp=yes\nUMask=0077')
elif 'is-active' in args:
    print('active')
"""


class FakeWsAppServer:
    """`codex app-server --listen ws://127.0.0.1:0 --ws-auth capability-token`, as the job's own unit runs it: it lets
    in only the token whose hash it was started with, and the turn runs on with nobody connected."""
    def __init__(self, token_hash):
        import socket
        self.token_hash, self.calls, self.conns = token_hash, [], []
        self.started, self.done = threading.Event(), False
        self.server = socket.create_server(('127.0.0.1', 0))
        self.port = self.server.getsockname()[1]
        threading.Thread(target=self.accept, daemon=True).start()

    def accept(self):
        while True:
            try:
                conn, _ = self.server.accept()
            except OSError:
                return
            threading.Thread(target=self.serve, args=(conn,), daemon=True).start()

    def close(self):
        self.server.close()
        import socket
        for c in self.conns:
            try:
                c.shutdown(socket.SHUT_RDWR)
                c.close()
            except OSError:
                pass

    def serve(self, conn):
        import hashlib, struct
        head = b''
        while b'\r\n\r\n' not in head:
            head += conn.recv(4096)
        token = next((l.split(b'Bearer ', 1)[1].strip() for l in head.split(b'\r\n') if l.lower().startswith(b'authorization:')), b'')
        if hashlib.sha256(token).hexdigest() != self.token_hash():
            conn.sendall(b'HTTP/1.1 401 Unauthorized\r\n\r\n')
            conn.close()
            return
        conn.sendall(b'HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n\r\n')
        self.conns.append(conn)
        buf = [b'']
        def take(n):
            while len(buf[0]) < n:
                chunk = conn.recv(65536)
                if not chunk:
                    raise EOFError
                buf[0] += chunk
            out, buf[0] = buf[0][:n], buf[0][n:]
            return out
        def out(m):
            data = json.dumps(m).encode()
            n = len(data)
            conn.sendall(bytes([0x81]) + (bytes([n]) if n < 126 else bytes([126]) + struct.pack('>H', n)) + data)
        def finish_turn():
            time.sleep(0.2)
            self.done = True
            out({'method': 'item/completed', 'params': {'item': {'type': 'agentMessage', 'text': 'Done after the restart.'}}})
            out({'method': 'turn/completed', 'params': {'turn': {'id': 't1', 'status': 'completed'}}})
        try:
            while True:
                first, second = take(2)
                n = second & 0x7F
                if n == 126:
                    n = struct.unpack('>H', take(2))[0]
                mask = take(4)
                m = json.loads(bytes(b ^ mask[i % 4] for i, b in enumerate(take(n))))
                self.calls.append({'method': m.get('method'), 'params': m.get('params')})
                if 'id' not in m:
                    continue
                method, params = m['method'], m.get('params') or {}
                if method == 'thread/start':
                    out({'id': m['id'], 'result': {'thread': {'id': THREAD}}})
                elif method == 'thread/resume':
                    turn = {'id': 't1', 'status': 'completed' if self.done else 'inProgress', 'items': []}
                    out({'id': m['id'], 'result': {'thread': {'id': params['threadId'], 'turns': [turn]}}})
                    if not self.done:
                        threading.Thread(target=finish_turn, daemon=True).start()
                elif method == 'turn/start':
                    out({'id': m['id'], 'result': {'turn': {'id': 't1', 'status': 'inProgress'}}})
                    self.started.set()  # and it runs on: the first connection never hears the end of it
                else:
                    out({'id': m['id'], 'result': {}})
        except (EOFError, OSError, ValueError):
            return


def job_session(jobs, job_id):
    with jobs.connect() as db:
        return db.execute('SELECT session_id FROM agent_jobs WHERE id=?', (job_id,)).fetchone()[0]


def job_row(jobs, job_id):
    with jobs.connect() as db:
        return db.execute('SELECT * FROM agent_jobs WHERE id=?', (job_id,)).fetchone()


def wait(jobs, job_id, done=('result', 'failed', 'cancelled'), seconds=20):
    end = time.time() + seconds
    while time.time() < end:
        job = jobs.get(job_id)
        if job['status'] in done:
            return job
        time.sleep(0.05)
    raise AssertionError('job still ' + jobs.get(job_id)['status'])


class FakeNetwork:
    """The Network's /api/fleet/agent-results for Codex on the owner's computer, as cloud/agent_results.py answers it:
    the hosted Machine (app token) and the laptop it paired (device token) of one owner. Like the control plane it
    only relays the sealed brief, with the keys each side published."""
    def __init__(self, device=False):
        self.jobs, self.sent, self.device = {}, [], device
        self.keys = {}  # endpoint -> public keys, as network_keys
        if device:
            from machine.fleet import network_crypto
            self.laptop_private = network_crypto.new_keys()
            self.keys['dev_1'] = network_crypto.public_keys(self.laptop_private)

    def hosted(self, body):
        self.sent.append(('hosted', body))
        what = body['action']
        if what == 'where':
            device = {'id': 'dev_1', 'label': 'Laptop', 'codex': self.device, 'online': self.device}
            if self.device and self.keys.get('dev_1'):
                device['keys'] = self.keys['dev_1']
            return {'codex': 'device' if self.device else None, 'chosen': None, 'devices': [device], 'me': 'm:hosted'}
        if what == 'dispatch':
            assert 'brief' not in body and body['to'] == 'dev_1'
            self.keys['m:hosted'] = body['keys']
            self.jobs[body['ticket_hash']] = {'sealed': body['sealed'], 'job': body['job']}
            return {'ok': True, 'device': 'Laptop', 'online': True}
        if what == 'cancel':
            self.jobs.get(body['ticket_hash'], {})['cancelled'] = True
            return {'ok': True}
        if what == 'fetch':
            found = [dict(ticket_hash=h, report=1, **j['result']) for h, j in self.jobs.items() if h in body['tickets'] and j.get('result') and not j.get('acked')]
            running = [{'ticket_hash': h, 'device': 'Laptop', 'progress': j['running']} for h, j in self.jobs.items()
                       if h in body['tickets'] and j.get('running') and not j.get('result')]
            return {'results': found, 'running': running}
        if what == 'ack':
            for r in body.get('receipts') or []:
                self.jobs[r['ticket_hash']]['acked'] = True
            return {'ok': True, 'acked': body.get('receipts') or []}
        raise ValueError(what)

    def laptop(self, body):
        self.sent.append(('laptop', body))
        what = body['action']
        if what == 'jobs':
            if body.get('keys'):
                self.keys['dev_1'] = body['keys']
            self.device = self.device or 'codex' in body['tools']
            out = []
            for h, j in self.jobs.items():
                if 'codex' in body['tools'] and not j.get('received') and not j.get('cancelled'):
                    j['taken'] = True
                    out.append({'ticket_hash': h, 'job': j['job'], 'tool': 'codex', 'sealed': j['sealed'], 'from': 'm:hosted',
                                'from_keys': self.keys.get('m:hosted')})
            return {'jobs': out, 'cancelled': [h for h, j in self.jobs.items() if j.get('taken') and j.get('cancelled')], 'me': 'dev_1'}
        if what == 'received':
            self.jobs[body['ticket_hash']]['received'] = True
            return {'ok': True}
        if what == 'progress':
            self.jobs[body['ticket_hash']]['received'] = True
            self.jobs[body['ticket_hash']]['running'] = body['progress']
            return {'ok': True}
        if what == 'done':
            self.jobs[body['ticket_hash']]['result'] = {k: v for k, v in body.items() if k not in ('action', 'ticket_hash')}
            return {'ok': True}
        raise ValueError(what)


def ticket_of(home, job_id):
    with home.connect() as db:
        return db.execute('SELECT token_hash FROM agent_jobs WHERE id=?', (job_id,)).fetchone()[0]


def handed(home, job_id, before=None):
    """'waiting' shows as a hand-off to the owner's computer starts; it is sealed, sent and its ticket kept right after.
    A retry keeps the job's row, so `before` (the last hand-off's ticket) doesn't count."""
    for _ in range(400):
        if ticket_of(home, job_id) not in (None, before):
            return
        time.sleep(0.05)
    raise AssertionError('not handed over')


class AgentJobs(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        # Remote results are fetched by hand. A job's worker calls watch() after it set the link a test waits for, so
        # the stand-in stays until every worker has ended (cleanups run in reverse): no poller outlives the test.
        from machine.agents import remote as agent_remote
        no_watch = patch.object(agent_remote, 'watch', lambda jobs: None)
        no_watch.start()
        self.addCleanup(no_watch.stop)
        self.addCleanup(lambda: [t.join(10) for t in threading.enumerate() if t.name == 'agent-job'])
        root = Path(self.tmp.name)
        self.bin = root / 'bin'
        self.bin.mkdir()
        for name, body in (('claude', FAKE_CLAUDE), ('codex', FAKE_CODEX), ('systemd-run', FAKE_SYSTEMD_RUN), ('systemctl', FAKE_SYSTEMCTL)):
            path = self.bin / name
            path.write_text(body.replace('PYTHON', sys.executable))
            path.chmod(path.stat().st_mode | stat.S_IXUSR)
        self.log = root / 'calls.jsonl'
        env = patch.dict(os.environ, {'PATH': f'{self.bin}{os.pathsep}{os.environ["PATH"]}', 'AJ_LOG': str(self.log), 'HOME': str(root / 'home')})
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop('CLAUDE_CONFIG_DIR', None)  # the owner's own; patch.dict puts it back
        (root / 'home').mkdir()
        app = patch.object(agent_jobs, 'DESKTOP_CODEX', ())  # never the real Codex app's codex
        app.start()
        self.addCleanup(app.stop)
        detach = patch.object(agent_jobs, 'can_detach', lambda: False)  # never a real systemd unit (DetachedCodex tests fake one)
        detach.start()
        self.addCleanup(detach.stop)
        agent_jobs._HOST.update(at=None, found=None)
        for obj, name in ((agent_jobs.BackgroundClaude, 'POLL'), (agent_jobs.AppServerCodex, 'POLL'), (agent_jobs.Watchdog, 'TICK')):
            poll = patch.object(obj, name, 0.05)
            poll.start()
            self.addCleanup(poll.stop)
        self.revised, self.sent, self.tickets, self.reported = [], [], {}, []
        self.store = machine_main.Store(root / 'events.sqlite', protect=True)
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': '2026-10-20T08:00:00+00:00',
                                             'title': 'Quarterly numbers', 'body': 'Can you sum up the numbers?', 'deleted': False,
                                             'metadata': {'from': 'sam@client.example', 'thread_id': 't1', 'labels': ['INBOX'],
                                                          'source_url': 'https://mail.example/t1'}}])
        with self.store.connect() as db:
            event_id = db.execute('SELECT id FROM events').fetchone()[0]
        self.sid = self.store.suggest('numbers', 'Sum up the quarterly numbers', 'Sam asks for a summary.', [event_id])['id']
        self.config = {'database': str(root / 'events.sqlite'), 'accounts': [], 'agents': {'timeout_minutes': 1}}

    def jobs(self, **config):
        self.config['agents'].update(config)
        card = lambda sid: {'card': {'title': 'Sum up the quarterly numbers', 'body': 'Sam asks for a summary.'}, 'drafts': self.drafts,
                            'links': ['https://mail.example/t1'], 'files': [], 'messages': '## Quarterly numbers\nCan you sum up the numbers?'} if sid == self.sid else None
        return agent_jobs.AgentJobs(self.store.connect, self.config, Path(self.tmp.name) / 'agent-jobs', card=card,
                                    revise=lambda sid, text, job=None: self.revised.append((sid, text)) or True, network=self.network)

    def network(self, body):
        """The Network's /api/fleet/agent-results, as the control plane answers it."""
        self.sent.append(body)
        if body['action'] == 'register':
            self.tickets[body['ticket_hash']] = body['job']
            return {'ok': True, 'mcp_url': 'https://app.example.test/mcp'}
        if body['action'] == 'fetch':
            return {'results': [r for r in self.reported if r['ticket_hash'] in body['tickets']]}
        receipts = body.get('receipts') or [{'ticket_hash': h, 'report': 1} for h in body.get('tickets') or []]
        self.reported = [r for r in self.reported if not any(r['ticket_hash'] == a['ticket_hash'] and int(r.get('report') or 1) == a['report'] for a in receipts)]
        return {'ok': True, 'acked': receipts}

    drafts = []

    def calls(self, tool=None):
        found = [json.loads(line) for line in self.log.read_text().splitlines()] if self.log.exists() else []
        return [c for c in found if tool is None or c['tool'] == tool]

    def test_only_tools_that_are_there_show(self):
        self.assertEqual([t['id'] for t in agent_jobs.tools(self.config)], ['claude', 'codex'])
        self.assertEqual(agent_jobs.tools({'agents': False}), [])
        self.assertEqual(agent_jobs.tools({'agents': {'codex': False}})[0]['id'], 'claude')
        with patch.dict(os.environ, {'PATH': '/nonexistent'}), patch.object(Path, 'home', return_value=Path('/nonexistent')):
            self.assertEqual(agent_jobs.tools({}), [])
        # A hosted Machine: Claude only with the owner's paired session, Codex only with its cloud environment.
        hosted = {'manage_url': 'https://app.example/m', 'agents': {}}
        self.assertEqual(agent_jobs.tools(hosted), [])
        hosted['agents'] = {'claude': {'session': 'cse_1', 'device': 'Laptop'}, 'codex': {'env': 'env_1'}}
        self.assertEqual(agent_jobs.tools(hosted), [{'id': 'claude', 'name': 'Claude Code', 'place': 'remote', 'device': 'Laptop'},
                                                    {'id': 'codex', 'name': 'Codex', 'place': 'cloud'}])

    def test_brief_has_the_task_links_files_and_what_done_looks_like(self):
        draft = self.jobs().draft(self.sid)
        self.assertIn('Sum up the quarterly numbers', draft['brief'])
        self.assertIn('https://mail.example/t1', draft['brief'])
        self.assertIn('card/messages.md', draft['brief'])
        self.assertIn('Done looks like', draft['brief'])
        # The hand-off sheet: one plain line and small chips for what it gets, never a link itself
        self.assertEqual(draft['line'], 'Picks up “Sum up the quarterly numbers” and reports back here. Sends nothing itself.')
        self.assertEqual([g['label'] for g in draft['gets']], ['1 message', 'messages.md', '1 link'])
        self.assertFalse(any('http' in g['label'] for g in draft['gets']))
        self.assertEqual(agent_jobs.gets_for({'message_kinds': ['email'] * 5, 'messages': 'x', 'drafts': [{'to_name': 'Robin Lee', 'body': 'Hi'}]}),
                         [{'kind': 'mail', 'label': '5 emails'}, {'kind': 'draft', 'label': 'Draft to Robin'}, {'kind': 'file', 'label': 'messages.md'}])
        self.assertEqual(agent_jobs.with_note('The job', ' Keep it short '), 'A note from me: Keep it short\n\nThe job')
        self.assertEqual(agent_jobs.with_note('The job', ''), 'The job')
        with self.assertRaises(ValueError):
            self.jobs().draft('nope')

    def test_claude_runs_as_a_background_session_and_a_follow_up_resumes_it(self):
        jobs = self.jobs()
        job = jobs.start(self.sid, 'claude', 'Summarize the card into summary.md')
        self.assertIn(job['status'], ('sent', 'running'))
        job = wait(jobs, job['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertIn('summary.md', job['summary'])
        self.assertEqual(job['links'], ['https://example.com/x'])
        self.assertEqual([f['path'] for f in job['files']], ['summary.md'])
        self.assertTrue(job['has_diff'])
        self.assertIn('+Summary of the card', jobs.diff(job['id']))
        # A named background session, so it shows in the owner's Claude apps: no permission mode, no bypass.
        call = self.calls('claude')[0]
        self.assertEqual(call['args'][:5], ['--bg', '--settings', '{"remoteControlAtStartup": true}', '--name', 'Sum up the quarterly numbers'])
        self.assertEqual(call['args'][-2:], ['--', 'Summarize the card into summary.md'])
        self.assertEqual(job['app'], 'Open in Claude')
        self.assertTrue(job['url'].startswith('https://claude.ai/code'))
        self.assertTrue(job['can_follow_up'])
        work = Path(call['cwd'])
        self.assertEqual(work.resolve(), (Path(self.tmp.name) / 'agent-jobs' / job['id'] / 'work').resolve())  # macOS: /var is /private/var
        self.assertEqual((work / 'BRIEF.md').read_text().strip(), 'Summarize the card into summary.md')
        self.assertIn('sum up the numbers', (work / 'card/messages.md').read_text())
        self.assertEqual(json.loads((work / '.claude/settings.json').read_text()), {'worktree': {'bgIsolation': 'none'}})
        self.assertFalse((work / '.git').exists())  # not a repository of its own, so the folder's trust carries over
        self.assertTrue((work.parent / 'git').is_dir())
        self.assertEqual(jobs.file(job['id'], 'summary.md'), (work / 'summary.md').resolve())
        for bad in ('../turn-1.jsonl', 'BRIEF.md', '/etc/passwd'):
            with self.assertRaises(ValueError):
                jobs.file(job['id'], bad)
        session = job['session_id'] if 'session_id' in job else None
        job = jobs.follow_up(job['id'], 'Add one more line')
        job = wait(jobs, job['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertEqual(job['turns'], 2)
        self.assertEqual(job['ask'], 'Add one more line')
        args = self.calls('claude')[1]['args']
        self.assertEqual(args[0], '--resume')
        self.assertNotIn('--name', args)
        self.assertIn('+More', jobs.diff(job['id']))
        with jobs.connect() as db:  # each turn's answer is kept, for the card's chat
            answers = json.loads(db.execute('SELECT answers FROM agent_jobs WHERE id=?', (job['id'],)).fetchone()['answers'])
        self.assertEqual(len(answers), 2)
        self.assertTrue(all(a['summary'] and a['at'] for a in answers))
        self.assertEqual([a['turn'] for a in answers], [1, 2])

    def test_a_look_at_the_claude_session_that_fails_once_does_not_end_the_job(self):
        jobs, looks, agents = self.jobs(), [], agent_jobs.BackgroundClaude.agents

        def sometimes(runner):
            looks.append(1)
            if len(looks) == 1:  # a busy computer: `claude agents` took too long
                raise agent_jobs.subprocess.TimeoutExpired('claude', 30)
            return [] if len(looks) == 2 else agents(runner)  # then it answered nothing readable
        with patch.object(agent_jobs.BackgroundClaude, 'agents', sometimes):
            job = wait(jobs, jobs.start(self.sid, 'claude', 'Summarize the card into summary.md')['id'])
        self.assertEqual((job['status'], job['error']), ('result', None))
        self.assertIn('summary.md', job['summary'])

    def test_a_claude_session_that_stays_away_is_gone(self):
        jobs = self.jobs()
        with patch.object(agent_jobs.BackgroundClaude, 'agents', lambda runner: []), patch.object(agent_jobs.BackgroundClaude, 'GONE', 0.2):
            job = wait(jobs, jobs.start(self.sid, 'claude', 'Summarize the card into summary.md')['id'])
        self.assertEqual((job['status'], job['error']), ('failed', 'The Claude Code session is gone'))

    def test_changes_with_bytes_that_are_not_utf8(self):
        # A job can write a Latin-1 file or a file name in another encoding: its changes still come back, the
        # diff with those bytes replaced, the file found on disk by its own name.
        jobs = self.jobs()
        work = jobs.work('aj_00000000000000b1')
        work.mkdir(parents=True)
        agent_jobs.git(work, 'init', '-q')
        agent_jobs.git(work, 'commit', '-q', '--allow-empty', '-m', 'The card, as handed off')
        (work / 'notes.txt').write_bytes(b'caf\xe9 \xa1hola!\n')
        odd = os.fsdecode(b'r\xe9sum\xe9.txt')
        try:
            (work / odd).write_bytes(b'x\n')
        except (OSError, UnicodeError):  # a file system that only takes UTF-8 names (macOS)
            odd = None
        files, diff = jobs.changes('aj_00000000000000b1')
        self.assertIn('+caf\ufffd \ufffdhola!', diff)
        paths = sorted(f['path'] for f in files)
        self.assertEqual(paths, ['notes.txt', 'r\ufffdsum\ufffd.txt'] if odd else ['notes.txt'])
        json.dumps(files).encode('utf-8')  # kept as it is shown: plain UTF-8
        diff.encode('utf-8')

    def test_claude_jobs_can_use_their_own_config_dir(self):
        other = Path(self.tmp.name) / 'claude-other'
        jobs = self.jobs(claude={'config_dir': str(other)})
        job = wait(jobs, jobs.start(self.sid, 'claude', 'Summarize the card into summary.md')['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertIn('summary.md', job['summary'])  # read from the transcript in that config dir
        self.assertEqual({c['config_dir'] for c in self.calls('claude')}, {str(other)})

    def test_remote_claude_goes_to_the_paired_session_and_its_result_comes_back_through_the_network(self):
        from machine.agents import remote as agent_remote
        jobs = self.jobs(claude={'place': 'remote', 'session': 'https://claude.ai/code/session_01AbCdEfGh1234', 'device': 'Laptop'})
        self.assertEqual(jobs.tools()[0], {'id': 'claude', 'name': 'Claude Code', 'place': 'remote', 'device': 'Laptop'})
        job = wait(jobs, jobs.start(self.sid, 'claude', 'Reply to Sam with the numbers')['id'], done=('waiting', 'failed'))
        end = time.time() + 10
        while not jobs.get(job['id'])['url'] and time.time() < end:  # waiting from the start; the link once it is sent
            time.sleep(0.05)
        job = jobs.get(job['id'])
        self.assertEqual(job['status'], 'waiting', job)
        self.assertEqual((job['url'], job['app'], job['device']), ('https://claude.ai/code/session_01AbCdEfGh1234', 'Open in Claude', 'Laptop'))
        call = self.calls('claude')[0]
        self.assertEqual(call['args'][-2:], ['--cloud', 'session_01AbCdEfGh1234'])
        ticket = call['prompt'].split('with ticket `', 1)[1].split('`', 1)[0]
        digest = __import__('hashlib').sha256(ticket.encode()).hexdigest()
        self.assertEqual(self.tickets, {digest: job['id']})  # only the hash went to the Network
        self.assertNotIn(ticket, json.dumps(self.sent))
        transcript = (Path(self.tmp.name) / 'agent-jobs' / job['id'] / 'turn-1.jsonl').read_text()
        self.assertNotIn(ticket, transcript)
        self.assertEqual(agent_remote.fetch(jobs), 0)
        self.reported.append({'ticket_hash': digest, 'summary': 'Drafted the reply.', 'draft': 'Hi Sam, here they are.',
                              'diff': '', 'links': ['https://example.com/pr/1']})
        self.assertEqual(agent_remote.fetch(jobs), 1)
        job = jobs.get(job['id'])
        self.assertEqual(job['status'], 'result')
        self.assertIn('Drafted the reply.', job['summary'])
        self.assertEqual(job['links'], ['https://example.com/pr/1'])
        self.assertTrue(job['draft_updated'])
        self.assertEqual(self.revised, [(self.sid, 'Hi Sam, here they are.')])
        self.assertEqual(self.sent[-1], {'action': 'ack', 'receipts': [{'ticket_hash': digest, 'report': 1}]})

    def test_a_cancelled_result_cannot_replace_the_card_draft(self):
        jobs = self.jobs()
        with patch.object(jobs, 'launch', lambda *a, **k: None):
            job = jobs.start(self.sid, 'claude', 'Rewrite draft')
        work = jobs.work(job['id'])
        (work / 'draft.md').write_text('An old result')
        jobs.finish(job['id'], 'cancelled', only_if=agent_jobs.ACTIVE)
        jobs.result(job['id'], 'old-session', 'Finished late', files=[{'path': 'draft.md', 'size': 13}], diff='')
        self.assertEqual(self.revised, [])
        self.assertEqual(jobs.get(job['id'])['status'], 'cancelled')

    def test_an_ack_failure_is_retried_after_recreating_the_jobs(self):
        from machine.agents import remote as agent_remote
        jobs = self.jobs(claude={'place': 'remote', 'session': 'session_01AbCdEfGh1234'})
        job = wait(jobs, jobs.start(self.sid, 'claude', 'Summarize')['id'], done=('waiting', 'failed'))
        end = time.time() + 10
        while not jobs.get(job['id'])['url'] and time.time() < end:
            time.sleep(.05)
        with jobs.connect() as db:
            digest = db.execute('SELECT token_hash FROM agent_jobs WHERE id=?', (job['id'],)).fetchone()[0]
        self.reported.append({'ticket_hash': digest, 'report': 1, 'summary': 'Ready', 'draft': 'The draft'})
        real = jobs._network
        def fail_ack(body):
            if body['action'] == 'ack':
                raise OSError('Connection lost')
            return real(body)
        jobs._network = fail_ack
        self.assertEqual(agent_remote.fetch(jobs), 1)
        self.assertEqual(jobs.get(job['id'])['status'], 'result')
        restarted = self.jobs()
        self.assertEqual(agent_remote.fetch(restarted), 0)
        self.assertEqual(self.reported, [])
        self.assertEqual(self.revised, [(self.sid, 'The draft')])
        with restarted.connect() as db:
            self.assertEqual(db.execute('SELECT acked FROM agent_result_receipts').fetchone()[0], 1)

    def test_cancel_or_an_owner_edit_between_checks_cannot_replace_the_draft(self):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        action = {'kind': 'email', 'to': ['sam@client.example'], 'body': 'Approved original', 'subject': 'Hi', 'revision': 'r1'}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(action), self.sid))
        jobs = self.jobs()
        jobs.revise = app.agent_revise
        with patch.object(jobs, 'launch', lambda *a, **k: None):
            job = jobs.start(self.sid, 'claude', 'Rewrite the draft')
        with jobs.connect() as db:
            claimed = dict(db.execute('SELECT * FROM agent_jobs WHERE id=?', (job['id'],)).fetchone())
        # Cancellation after the result's first check is validated in the same transaction as the edit.
        jobs.finish(job['id'], 'cancelled', only_if=agent_jobs.ACTIVE)
        with self.assertRaisesRegex(ValueError, 'stopped or the draft changed'):
            app.agent_revise(self.sid, 'Stale', claimed)
        with jobs.connect() as db:
            db.execute("UPDATE agent_jobs SET status='running' WHERE id=?", (job['id'],))
        self.store.revise_draft(self.sid, 'r1', 'dashboard', body='Owner revised it')
        with self.assertRaisesRegex(ValueError, 'stopped or the draft changed'):
            app.agent_revise(self.sid, 'Stale', claimed)
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])['body'], 'Owner revised it')

    def test_dashboard_agent_rewrite_can_save_a_matching_description(self):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, self.config
        action = {'kind': 'email', 'to': ['sam@client.example'], 'body': 'Thursday works.', 'subject': 'Time', 'revision': 'r1'}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=?,body=? WHERE id=?",
                       (json.dumps(action), 'The reply offers Thursday.', self.sid))
        jobs = self.jobs()
        jobs.revise = app.agent_revise
        with patch.object(jobs, 'launch', lambda *a, **k: None):
            job = jobs.start(self.sid, 'claude', 'Review the draft')
            self.assertTrue(jobs.result(job['id'], 'test-session', 'The draft is ready.', files=[]))
            with patch.object(jobs, 'launch') as launch:
                jobs.follow_up(job['id'], 'Decline Thursday.')
            self.assertIn('The reply offers Thursday.', launch.call_args.args[1])
            draft = jobs.work(job['id']) / 'draft.md'
            draft.write_text('Thursday will not work.\n', encoding='utf-8')
            self.assertTrue(jobs.result(job['id'], 'test-session', 'To-do description: The draft declines Thursday.\n\nUpdated it.',
                                        files=[{'path': 'draft.md', 'size': 24}]))
        with self.store.connect() as db:
            row = db.execute('SELECT next_action,body FROM suggestions WHERE id=?', (self.sid,)).fetchone()
        self.assertEqual(row['body'], 'The draft declines Thursday.')
        self.assertEqual(json.loads(row['next_action'])['body'], 'Thursday will not work.')
        self.assertEqual(jobs.get(job['id'])['summary'], 'Updated it.')

    def test_a_replacement_during_ack_wait_updates_the_result_once(self):
        from machine.agents import remote as agent_remote
        jobs = self.jobs(claude={'place': 'remote', 'session': 'session_01AbCdEfGh1234'})
        with patch.object(jobs, 'launch', lambda *a, **k: None):
            job = jobs.start(self.sid, 'claude', 'Summarize')
        digest = 'a' * 64
        with jobs.connect() as db:
            db.execute("UPDATE agent_jobs SET status='waiting',token_hash=? WHERE id=?", (digest, job['id']))
        self.reported.append({'ticket_hash': digest, 'report': 1, 'summary': 'First', 'draft': 'First draft'})
        network = jobs._network
        def replaced(body):
            if body['action'] == 'ack':
                self.reported[:] = [{'ticket_hash': digest, 'report': 2, 'summary': 'Corrected', 'draft': 'Corrected draft'}]
                return {'ok': True, 'acked': []}
            return network(body)
        jobs._network = replaced
        self.assertEqual(agent_remote.fetch(jobs), 1)
        jobs._network = network
        self.assertEqual(agent_remote.fetch(jobs), 1)
        self.assertEqual(jobs.get(job['id'])['summary'], 'Corrected')
        self.assertEqual(self.revised, [(self.sid, 'First draft'), (self.sid, 'Corrected draft')])
        self.assertEqual(agent_remote.fetch(jobs), 0)

    def test_a_worker_that_dies_after_its_turn_fails_the_job_and_keeps_its_work(self):
        # Reading the changes back raised after the turn ended: the job stayed 'running' with no thread behind it.
        jobs = self.jobs()
        broken = UnicodeDecodeError('utf-8', b'\xa1', 0, 1, 'invalid start byte')
        with patch.object(agent_jobs.AgentJobs, 'changes', side_effect=broken):
            job = wait(jobs, jobs.start(self.sid, 'claude', 'Summarize the card into summary.md')['id'])
        self.assertEqual(job['status'], 'failed', job)
        self.assertEqual(job['error'], agent_jobs.LOST)
        work = jobs.work(job['id'])
        self.assertTrue((work / 'summary.md').is_file())  # the work stays, for Try again
        self.assertFalse((jobs.folder(job['id']) / agent_jobs.HEARTBEAT_FILE).exists())
        self.assertEqual(wait(jobs, jobs.retry(job['id'])['id'])['status'], 'result')

    def test_busy_leaves_out_a_running_job_whose_worker_is_gone(self):
        jobs = self.jobs()
        with patch.object(jobs, 'launch', lambda *a, **k: None):
            job = jobs.start(self.sid, 'claude', 'Summarize')
        folder = jobs.folder(job['id'])
        old = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=agent_jobs.STALE + 60)).isoformat()
        with jobs.connect() as db:
            db.execute("UPDATE agent_jobs SET status='running',updated_at=? WHERE id=?", (old, job['id']))

        def busy():
            with self.store.connect() as db:
                return [r['id'] for r in machine_app_action_runs.active_work(db)['agent_jobs']]
        stale = time.time() - agent_jobs.STALE - 60
        for found in folder.glob('turn-*.jsonl'):
            os.utime(found, (stale, stale))
        self.assertEqual(busy(), [])  # no heartbeat, transcript line or update for STALE: nothing runs it
        with agent_jobs.Heartbeat(folder):
            self.assertEqual(busy(), [job['id']])  # its worker beats
        self.assertEqual(busy(), [])
        (folder / agent_jobs.SERVER_FILE).write_text(json.dumps({'unit': 'the-machine-job-x.service', 'port': 1, 'token': 'a' * 32}))
        with patch.object(agent_jobs, 'unit_active', lambda unit: True):
            self.assertEqual(busy(), [job['id']])  # its detached Codex app server runs on
        with jobs.connect() as db:
            db.execute("UPDATE agent_jobs SET updated_at=? WHERE id=?", (agent_jobs.now(), job['id']))
        self.assertEqual(busy(), [job['id']])  # updated just now
        with jobs.connect() as db:
            db.execute("UPDATE agent_jobs SET status='waiting',place='device',updated_at=? WHERE id=?", (old, job['id']))
        self.assertEqual(busy(), [job['id']])  # it runs elsewhere: a restart here doesn't cut it off

    def test_a_previous_turn_cannot_complete_or_fail_the_retry(self):
        jobs = self.jobs()
        with patch.object(jobs, 'launch', lambda *a, **k: None):
            job = jobs.start(self.sid, 'claude', 'Summarize')
            jobs.finish(job['id'], 'cancelled', only_if=agent_jobs.ACTIVE)
            retried = jobs.retry(job['id'])
        self.assertEqual(retried['turns'], 2)
        jobs.result(job['id'], 'stale', 'Old completion', files=[], diff='', turn=1)
        jobs.finish(job['id'], 'failed', error='Old error', turn=1)
        jobs.progress(job['id'], 'Old progress', turn=1)
        jobs.session(job['id'], 'stale-session', turn=1)
        self.assertEqual(jobs.get(job['id'])['status'], 'sent')
        self.assertIsNone(jobs.get(job['id'])['progress'])
        with jobs.connect() as db:
            self.assertIsNone(db.execute('SELECT session_id FROM agent_jobs WHERE id=?', (job['id'],)).fetchone()[0])

    def test_codex_on_my_computer_runs_on_the_paired_computer_and_comes_back(self):
        """Where Codex runs: On my computer. The hosted Machine hands the job over the Network, the owner's paired
        computer runs it with its own Codex and reports back; nothing of Codex is on the hosted Machine."""
        from machine.agents import remote as agent_remote
        net = FakeNetwork()
        hosted = dict(self.config, manage_url='https://app.example.test/setup', agents={'timeout_minutes': 1})
        home = agent_jobs.AgentJobs(self.store.connect, hosted, Path(self.tmp.name) / 'hosted-jobs',
                                    card=lambda sid: {'card': {'title': 'Fix the typo'}, 'drafts': [], 'links': [], 'files': [], 'messages': ''} if sid == self.sid else None,
                                    network=net.hosted)
        self.assertEqual(home.tools(wait=True), [])  # no computer of theirs takes Codex jobs yet
        laptop_store = machine_main.Store(Path(self.tmp.name) / 'laptop.sqlite', protect=True)
        laptop = agent_jobs.AgentJobs(laptop_store.connect, {'database': str(Path(self.tmp.name) / 'laptop.sqlite'), 'accounts': [], 'agents': {'timeout_minutes': 1}},
                                      Path(self.tmp.name) / 'laptop-jobs', network=net.laptop)
        signed_in = lambda argv, *rest: (0, 'Logged in using ChatGPT') if argv[1:] == ['login', 'status'] else (1, '')
        agent_remote._ready.update(at=None)
        self.assertEqual(agent_remote.serve_once(laptop, signed_in), 0)
        self.assertEqual({k: v for k, v in net.sent[-1][1].items() if k != 'keys'}, {'action': 'jobs', 'tools': ['codex']})
        self.assertEqual(set(net.sent[-1][1]['keys']), {'v', 'box', 'sign', 'sig', 'kem', 'kem_sig'})  # public halves only
        home._where['at'] = None
        self.assertEqual(home.tools(wait=True), [{'id': 'codex', 'name': 'Codex', 'place': 'device', 'device': 'Laptop'}])
        job = wait(home, home.start(self.sid, 'codex', 'Fix the typo in README')['id'], done=('waiting', 'failed'))
        self.assertEqual((job['status'], job['device'], job['can_follow_up']), ('waiting', 'Laptop', False), job)
        self.assertEqual(self.calls('codex'), [])  # nothing ran on the hosted Machine
        handed(home, job['id'])
        self.assertEqual(home.get(job['id'])['status'], 'waiting', home.get(job['id']))
        [(ticket, waiting)] = net.jobs.items()
        self.assertNotIn('Fix the typo', json.dumps(net.sent))  # the Network only ever saw it sealed
        self.assertNotIn('Fix the typo', json.dumps(waiting))
        # The laptop takes it, runs it with its own Codex, and reports back
        original_network = laptop.network
        def lost_receipt(body):
            if body['action'] == 'received':
                raise OSError('Synthetic lost receipt before relay acknowledgment')
            return original_network(body)
        laptop.network = lost_receipt
        with self.assertRaises(OSError):
            agent_remote.serve_once(laptop, signed_in)
        laptop.network = original_network
        self.assertEqual(agent_remote.serve_once(laptop, signed_in), 0)  # same durable ticket, not another launch
        with laptop_store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM agent_jobs').fetchone()[0], 1)
            local = db.execute('SELECT * FROM agent_jobs').fetchone()
        self.assertEqual((local['place'], local['token_hash'], local['suggestion_id'][:4]), ('local', ticket, 'net:'))
        wait(laptop, local['id'])
        self.assertTrue(self.calls('codex'))
        agent_remote.serve_once(laptop, signed_in)
        self.assertIn('summary', net.jobs[ticket]['result'])
        self.assertEqual(agent_remote.fetch(home), 1)
        job = home.get(job['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertEqual(job['summary'], net.jobs[ticket]['result']['summary'])
        self.assertEqual(net.sent[-1], ('hosted', {'action': 'ack', 'receipts': [{'ticket_hash': ticket, 'report': 1}]}))
        agent_remote.serve_once(laptop, signed_in)  # reported once
        self.assertEqual(sum(1 for who, body in net.sent if body['action'] == 'done'), 1)

    def test_codex_on_my_computer_that_stops_there_says_why_here(self):
        from machine.agents import remote as agent_remote
        net = FakeNetwork(device=True)
        hosted = dict(self.config, manage_url='https://app.example.test/setup', agents={})
        home = agent_jobs.AgentJobs(self.store.connect, hosted, Path(self.tmp.name) / 'hosted-jobs',
                                    card=lambda sid: {'card': {'title': 'Fix'}, 'drafts': [], 'links': [], 'files': [], 'messages': ''}, network=net.hosted)
        job = wait(home, home.start(self.sid, 'codex', 'Fix it')['id'], done=('waiting', 'failed'))
        handed(home, job['id'])
        [ticket] = net.jobs
        net.jobs[ticket]['running'] = 'Editing README.md'
        agent_remote.fetch(home)
        self.assertEqual(home.get(job['id'])['progress'], 'On Laptop: Editing README.md')
        net.jobs[ticket]['result'] = {'summary': 'Codex is not signed in here', 'failed': True, 'error_kind': 'failed'}
        self.assertEqual(agent_remote.fetch(home), 1)
        self.assertEqual((home.get(job['id'])['status'], home.get(job['id'])['error']), ('failed', 'Codex is not signed in here'))
        # Cancel here: the Network hears it
        second = wait(home, home.retry(job['id'])['id'], done=('waiting', 'failed'))
        handed(home, second['id'], before=ticket)  # the retry's own hand-off, not the first one's ticket
        home.cancel(second['id'])
        self.assertIn(('hosted', {'action': 'cancel', 'ticket_hash': ticket_of(home, second['id'])}), net.sent)

    def test_a_cancel_while_the_hand_off_goes_out_stops_it_there_too(self):
        net = FakeNetwork(device=True)
        hosted = dict(self.config, manage_url='https://app.example.test/setup', agents={})
        home = agent_jobs.AgentJobs(self.store.connect, hosted, Path(self.tmp.name) / 'hosted-jobs',
                                    card=lambda sid: {'card': {'title': 'Fix'}, 'drafts': [], 'links': [], 'files': [], 'messages': ''}, network=net.hosted)
        sending, release = threading.Event(), threading.Event()
        def slow(body):  # the dispatch is on its way when the owner cancels
            if body['action'] == 'dispatch':
                sending.set()
                release.wait(10)
            return net.hosted(body)
        home._network = slow
        job_id = home.start(self.sid, 'codex', 'Fix it')['id']
        self.assertTrue(sending.wait(10))
        home.cancel(job_id)  # no ticket yet: nothing to cancel on the Network so far
        release.set()
        job = wait(home, job_id, done=('cancelled',))
        handed(home, job_id)
        self.assertEqual(job['status'], 'cancelled')
        stopped = ('hosted', {'action': 'cancel', 'ticket_hash': ticket_of(home, job_id)})
        end = time.time() + 10
        while stopped not in net.sent and time.time() < end:  # it goes out right after the ticket is kept
            time.sleep(0.02)
        self.assertIn(stopped, net.sent)

    def test_a_computer_without_codex_signed_in_takes_no_jobs(self):
        from machine.agents import remote as agent_remote
        net = FakeNetwork()
        laptop_store = machine_main.Store(Path(self.tmp.name) / 'laptop.sqlite', protect=True)
        laptop = agent_jobs.AgentJobs(laptop_store.connect, {'database': str(Path(self.tmp.name) / 'laptop.sqlite'), 'accounts': [], 'agents': {}},
                                      Path(self.tmp.name) / 'lj', network=net.laptop)
        agent_remote._ready.update(at=None)
        net.jobs['f' * 64] = {'sealed': {}, 'job': 'aj_1'}
        self.assertEqual(agent_remote.serve_once(laptop, lambda *a: (1, 'Not logged in')), 0)
        self.assertEqual(net.sent[-1][1]['tools'], [])
        agent_remote._ready.update(at=None)
        laptop.config['agents'] = {'codex': {'serve': False}}
        self.assertFalse(agent_remote.codex_ready(laptop, lambda *a: (0, 'Logged in')))

    def test_a_brief_for_another_computer_or_not_from_their_machine_is_never_run(self):
        from machine.agents import remote as agent_remote
        from machine.fleet import network_crypto as nc
        net = FakeNetwork()
        laptop_store = machine_main.Store(Path(self.tmp.name) / 'laptop.sqlite', protect=True)
        laptop = agent_jobs.AgentJobs(laptop_store.connect, {'database': str(Path(self.tmp.name) / 'laptop.sqlite'), 'accounts': [], 'agents': {}},
                                      Path(self.tmp.name) / 'lj', network=net.laptop)
        signed_in = lambda argv, *rest: (0, 'Logged in') if argv[1:] == ['login', 'status'] else (1, '')
        agent_remote._ready.update(at=None)
        agent_remote.serve_once(laptop, signed_in)
        mine = net.keys['dev_1']
        hosted, other_computer, stranger = nc.new_keys(), nc.new_keys(), nc.new_keys()
        net.keys['m:hosted'] = nc.public_keys(hosted)
        def hand(ticket, body, private, to_public, device='dev_1'):
            net.jobs[ticket] = {'job': 'aj_x', 'sealed': nc.seal(body, private, to_public, agent_remote.job_context('m:hosted', device, ticket))}
        hand('a' * 64, {'brief': 'For the other computer'}, hosted, nc.public_keys(other_computer))  # sealed for another key
        hand('b' * 64, {'brief': 'For this computer, bound to another'}, hosted, mine, device='dev_2')  # bound to another computer
        hand('c' * 64, {'brief': 'Made up on the way'}, stranger, mine)  # not signed by their Machine
        self.assertEqual(agent_remote.serve_once(laptop, signed_in), 0)
        self.assertEqual(self.calls('codex'), [])
        with laptop_store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM agent_jobs').fetchone()[0], 0)
        self.assertEqual({h: j['result']['error_kind'] for h, j in net.jobs.items()}, {'a' * 64: 'sealed', 'b' * 64: 'sealed', 'c' * 64: 'sealed'})
        # Their Machine's keys changed after this computer pinned them: nothing opens until it is paired again
        net.keys['m:hosted'] = nc.public_keys(nc.new_keys())
        hand('d' * 64, {'brief': 'After a key change'}, hosted, mine)
        agent_remote.serve_once(laptop, signed_in)
        self.assertIn('Pair this computer again', net.jobs['d' * 64]['result']['summary'])

    def test_codex_cloud_runs_there_and_its_diff_comes_back(self):
        from machine.agents import remote as agent_remote
        jobs = self.jobs(codex={'place': 'cloud', 'env': 'env_123'})
        with patch.object(agent_remote, 'CODEX_POLL', 0.05):
            job = wait(jobs, jobs.start(self.sid, 'codex', 'Fix the typo in README')['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertEqual(self.calls('codex')[0]['args'][:4], ['cloud', 'exec', '--env', 'env_123'])
        self.assertEqual([f['path'] for f in job['files']], ['README.md'])
        self.assertIn('+the', jobs.diff(job['id']))
        self.assertEqual((job['url'], job['app']), ('https://chatgpt.com/codex/tasks/task_e_0123456789abcdef0123456789abcdef', 'Open in Codex cloud'))
        self.assertFalse(job['can_follow_up'])

    def test_a_look_at_codex_cloud_that_fails_once_does_not_end_the_job(self):
        from machine.agents import remote as agent_remote
        jobs, run, looks = self.jobs(codex={'place': 'cloud', 'env': 'env_123'}), agent_remote._run, []

        def sometimes(argv, *args):
            if argv[1:3] == ['cloud', 'list']:
                looks.append(1)
                if len(looks) == 1:
                    raise agent_remote.subprocess.TimeoutExpired('codex', 60)
            return run(argv, *args)
        with patch.object(agent_remote, 'CODEX_POLL', 0.05), patch.object(agent_remote, '_run', sometimes):
            job = wait(jobs, jobs.start(self.sid, 'codex', 'Fix the typo in README')['id'])
        self.assertEqual((job['status'], job['error']), ('result', None))

    def test_claude_falls_back_to_print_mode_when_the_folder_is_not_trusted(self):
        with patch.dict(os.environ, {'AJ_UNTRUSTED': '1'}):
            jobs = self.jobs()
            job = wait(jobs, jobs.start(self.sid, 'claude', 'Summarize the card into summary.md')['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertEqual(job['summary'], 'Wrote summary.md. See https://example.com/x')
        self.assertEqual(self.calls('claude')[1]['args'], ['-p', '--output-format', 'stream-json', '--verbose'])
        self.assertFalse(job.get('url'))
        jobs = self.jobs(claude={'background': False})
        wait(jobs, jobs.follow_up(job['id'], 'More')['id'])
        self.assertEqual(self.calls('claude')[-1]['args'], ['-p', '--output-format', 'stream-json', '--verbose', '--resume', 'sess-1'])

    def test_a_rewritten_draft_goes_back_on_the_card_once(self):
        self.drafts = [{'kind': 'email', 'to': 'sam@client.example', 'subject': 'Numbers', 'body': 'Hi Sam'}]
        jobs = self.jobs()
        self.assertIn('draft.md', jobs.draft(self.sid)['brief'])
        job = wait(jobs, jobs.start(self.sid, 'claude', 'Rewrite the draft')['id'])
        self.assertEqual(self.revised, [(self.sid, 'Hi Sam,\n\nHere are the numbers.')])
        self.assertTrue(job['draft_updated'])
        job = wait(jobs, jobs.follow_up(job['id'], 'Shorter draft')['id'])
        self.assertEqual(len(self.revised), 1)  # unchanged draft.md: the owner's own edits stay
        self.assertFalse(job['draft_updated'])

    def test_codex_runs_in_the_app_server_so_the_thread_shows_in_the_codex_app(self):
        with patch.object(agent_jobs, 'DESKTOP_CODEX', (str(self.bin / 'codex'),)):
            self.assertEqual(agent_jobs.desktop_codex(), str(self.bin / 'codex'))  # the app's own codex when it is there
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt, approve this')['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertEqual(job['summary'], 'Wrote out.txt.')
        self.assertEqual([f['path'] for f in job['files']], ['out.txt'])
        call = self.calls('codex')[0]
        self.assertEqual(call['args'], ['app-server', '--listen', 'stdio://'])
        methods = [c.get('method') for c in call['calls'] if 'method' in c]
        self.assertEqual(methods[:3], ['initialize', 'initialized', 'thread/start'])
        self.assertIn({'method': 'thread/name/set', 'params': {'threadId': THREAD, 'name': 'Sum up the quarterly numbers'}}, call['calls'])  # the card's title
        self.assertIn({'answer': {'decision': 'decline'}}, call['calls'])  # nothing is approved on the owner's behalf
        self.assertEqual(job['url'], 'codex://threads/' + THREAD)
        self.assertEqual(job['app'], 'Open in Codex')
        wait(jobs, jobs.follow_up(job['id'], 'Again')['id'])
        resume = [c for c in self.calls('codex')[1]['calls'] if c.get('method') == 'thread/resume']
        self.assertEqual(resume[0]['params']['threadId'], THREAD)

    def test_a_follow_up_while_the_thread_is_open_in_the_codex_app_goes_on_in_the_same_conversation_there(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
        self.assertFalse(job['opens_later'])  # done: the Codex app can open it
        with patch.dict(os.environ, {'AJ_WRITER': '1'}):
            job = wait(jobs, jobs.follow_up(job['id'], 'Make it longer')['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertEqual(job['summary'], 'Changed it in the Codex app.')
        self.assertEqual(job['url'], 'codex://threads/' + THREAD)  # the same thread, not a copy
        queued = self.calls('codex')
        self.assertIn({'thread': THREAD, 'message': 'Make it longer'}, [{k: c.get(k) for k in ('thread', 'message')} for c in queued if c['args'][:1] == ['queue']])
        methods = [c.get('method') for c in self.calls('codex')[-1]['calls'] if 'method' in c]
        self.assertNotIn('thread/fork', methods)
        self.assertNotIn('turn/start', methods)  # the Codex app runs it, in the conversation the owner has open
        self.assertIn('thread/turns/list', methods)
        self.assertNotIn('Make it longer', (Path(self.tmp.name) / 'agent-jobs' / job['id'] / agent_jobs.QUEUED_FILE).read_text())  # only its hash

    def test_a_follow_up_after_its_work_folder_was_removed_carries_on_in_the_same_thread(self):
        """The work folder deleted from outside the Machine (a disk cleanup): Ask for changes once failed to start the
        agent (no folder to run in); it makes the folder again and carries on in the job's own thread."""
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
        shutil.rmtree(jobs.work(job['id']))
        job = wait(jobs, jobs.follow_up(job['id'], 'Make it longer')['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertTrue(jobs.work(job['id']).is_dir())
        calls = self.calls('codex')[-1]['calls']
        self.assertIn({'method': 'thread/resume', 'params': {'threadId': THREAD}}, calls)
        self.assertEqual([c['params']['input'][0]['text'] for c in calls if c.get('method') == 'turn/start'], ['Make it longer'])

    def test_a_follow_up_the_codex_app_runs_is_followed_again_after_a_restart(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
        with patch.dict(os.environ, {'AJ_WRITER': '1'}):
            job = jobs.follow_up(job['id'], 'hang on, then stop')
            folder = Path(self.tmp.name) / 'agent-jobs' / job['id']
            for _ in range(200):
                if (folder / agent_jobs.QUEUED_FILE).exists():
                    break
                time.sleep(0.05)
            self.assertTrue(jobs.get(job['id'])['status'] == 'running' and not jobs.get(job['id'])['opens_later'])  # the Codex app can open it
            # The Machine restarts: its new service follows the same turn in the Codex app, from its first read.
            queued = json.loads((folder / agent_jobs.QUEUED_FILE).read_text())
            # The old service is gone first: its follower would otherwise read the same queue and end the turn itself.
            jobs.cancel(job['id'])
            [t.join(10) for t in threading.enumerate() if t.name == 'agent-job']
            self.assertEqual(jobs.get(job['id'])['status'], 'cancelled')
            again = self.jobs()
            runner = agent_jobs.AppServerCodex(str(self.bin / 'codex'))
            state = {'size': 0, 'n': 0, 'summary': '', 'error': '', 'status': None}
            q = Path(os.environ['HOME']) / 'codex-queue.json'
            part = q.with_name(q.name + '.test')  # whole, as the app writes it: the old app server may still poll it
            part.write_text(json.dumps({**json.loads(q.read_text()), 'text': 'done now', 'reads': 1}))
            os.replace(part, q)
            import subprocess
            proc = subprocess.Popen([str(self.bin / 'codex'), 'app-server'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            self.addCleanup(lambda: (proc.kill(), proc.wait(), proc.stdin.close(), proc.stdout.close()))
            with open(folder / 'turn-x.jsonl', 'ab') as log:
                session, summary = runner.follow(agent_jobs.StdioLines(proc), agent_jobs.Handle(lambda: None), log, state,
                                                 dict(again.named(job_row(again, job['id'])), session_id=THREAD), lambda line: None, 60)
            self.assertEqual((session, summary), (THREAD, 'Changed it in the Codex app.'))
            self.assertEqual(queued['thread'], THREAD)

    def test_a_follow_up_while_the_thread_is_open_in_an_older_codex_app_goes_on_in_a_copy(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
        with patch.dict(os.environ, {'AJ_WRITER': '1', 'AJ_NO_QUEUE': '1'}):
            job = wait(jobs, jobs.follow_up(job['id'], 'Again')['id'])
        self.assertEqual(job['status'], 'result', job)
        self.assertEqual(job['url'], 'codex://threads/' + FORK)  # the card opens the copy now
        calls = [c for c in self.calls('codex') if 'calls' in c][-1]['calls']
        self.assertIn({'method': 'thread/fork', 'params': {'threadId': THREAD}}, calls)
        self.assertIn({'method': 'thread/name/set', 'params': {'threadId': FORK, 'name': 'Sum up the quarterly numbers'}}, calls)
        self.assertEqual([c['params']['threadId'] for c in calls if c.get('method') == 'turn/start'], [FORK])

    def test_when_it_cannot_go_on_the_card_says_to_carry_on_in_codex(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
        with patch.dict(os.environ, {'AJ_WRITER': 'nofork', 'AJ_NO_QUEUE': '1'}):
            job = wait(jobs, jobs.follow_up(job['id'], 'Again')['id'])
        self.assertEqual((job['status'], job['error_kind']), ('failed', 'busy'))
        self.assertIn('open in the Codex app', job['error'])
        self.assertEqual((job['url'], job['app']), ('codex://threads/' + THREAD, 'Open in Codex'))

    def test_codex_falls_back_to_exec_without_the_app_server(self):
        with patch.dict(os.environ, {'AJ_NO_APPSERVER': '1'}):
            jobs = self.jobs()
            job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
            self.assertEqual(job['status'], 'result', job)
            self.assertEqual(self.calls('codex')[0]['args'], ['exec', '--json', '-'])
            jobs = self.jobs(codex={'app_server': False})
            wait(jobs, jobs.follow_up(job['id'], 'Again')['id'])
            self.assertEqual(self.calls('codex')[-1]['args'], ['exec', 'resume', '--json', 'thread-1', '-'])

    def test_one_job_per_card_at_a_time_and_cancel_stops_it(self):
        jobs = self.jobs()
        job = jobs.start(self.sid, 'claude', 'sleep a while')
        with self.assertRaisesRegex(ValueError, 'already on this to-do'):
            jobs.start(self.sid, 'codex', 'Something else')
        for _ in range(100):
            if self.calls():
                break
            time.sleep(0.05)
        job = jobs.cancel(job['id'])
        self.assertEqual(job['status'], 'cancelled')
        self.assertEqual(wait(jobs, job['id'])['status'], 'cancelled')
        with self.assertRaises(ValueError):
            jobs.cancel(job['id'])

    def test_a_cancel_before_the_cli_started_stops_it_and_stays_canceled(self):
        jobs = self.jobs()
        with self.store.connect() as db:
            db.execute('DELETE FROM error_feed')
        # Canceled after its worker claimed it, before the CLI process was there to stop
        with patch.object(jobs, 'work_back', lambda job_id: jobs.cancel(job_id)):
            job_id = jobs.start(self.sid, 'claude', 'sleep then stop')['id']
            workers = [t for t in threading.enumerate() if t.name == 'agent-job']
            [t.join(20) for t in workers]
        self.assertFalse([t for t in workers if t.is_alive()], 'the CLI ran on after the cancel')
        job = jobs.get(job_id)
        self.assertEqual((job['status'], job['error_kind']), ('cancelled', 'cancelled'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM error_feed').fetchone()[0], 0)

    def test_a_failure_shows_and_can_be_tried_again(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'claude', 'this will fail')['id'])
        self.assertEqual((job['status'], job['error']), ('failed', 'It broke'))
        with patch.object(jobs, 'launch') as launch:
            jobs.retry(job['id'])
        # It had a session: Try again carries on there, and starts over from the brief only if that is gone.
        launch.assert_called_once_with(job['id'], agent_jobs.CARRY_ON, resume=job_session(jobs, job['id']), fresh='this will fail')

    def test_a_cli_failure_gets_its_own_code_owner_text_and_feed_text(self):
        jobs = self.jobs()
        # No CLI runs: only how finish() words a failure is checked, so no stopped run can report its own in between
        no_run = patch.object(jobs, 'launch')
        no_run.start()
        self.addCleanup(no_run.stop)
        cases = [('claude', 'Invalid API key · Please run /login', 'signed_out', 'run claude in a terminal and type /login', 'signed out'),
                 ('codex', 'unexpected status 401 Unauthorized', 'signed_out', 'run codex login', 'signed out'),
                 ('claude', 'Claude AI usage limit reached|1764990000', 'limit', 'usage limit', 'quota exceeded'),
                 ('claude', 'API Error: 529 {"type":"error","error":{"type":"overloaded_error"}}', 'unavailable', 'Try again in a few minutes', 'service unavailable'),
                 ('claude', 'error_max_turns', 'max_turns', 'ran out of turns', 'iteration limit exceeded'),
                 ('claude', 'error_during_execution', 'cli_error', 'stopped with an error partway through', 'unknown error'),
                 ('claude', '', 'cli_error', 'stopped with an error partway through', 'unknown error'),
                 ('claude', 'It broke', 'cli_error', 'It broke', 'unknown error')]
        for tool, said, kind, shown, feed in cases:
            with self.subTest(said=said):
                job_id = jobs.start(self.sid, tool, 'sleep then stop')['id']
                jobs.cancel(job_id)
                with self.store.connect() as db:
                    db.execute("UPDATE agent_jobs SET status='running' WHERE id=?", (job_id,))
                    db.execute('DELETE FROM error_feed')
                jobs.finish(job_id, 'failed', error=said, error_kind='failed')
                job = jobs.get(job_id)
                self.assertEqual(job['error_kind'], kind)
                self.assertIn(shown, job['error'])
                with self.store.connect() as db:  # the feed gets the code and our own words: never empty, never the CLI's
                    self.assertEqual([tuple(r) for r in db.execute('SELECT kind,message,location FROM error_feed')],
                                     [(kind, feed, 'machine/agents/jobs.py:' + tool)])
        # A code a runner already gave (timeout, missing, ...) stays as it was
        job_id = jobs.start(self.sid, 'claude', 'sleep then stop')['id']
        jobs.cancel(job_id)
        jobs.finish(job_id, 'failed', error='It ran too long', error_kind='timeout')
        self.assertEqual((jobs.get(job_id)['error_kind'], jobs.get(job_id)['error']), ('timeout', 'It ran too long'))

    def test_try_again_after_a_restart_carries_on_in_the_same_codex_thread(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
        with self.store.connect() as db:  # as recover() leaves a job that was running when The Machine restarted
            db.execute("UPDATE agent_jobs SET status='running' WHERE id=?", (job['id'],))
        jobs.recover()
        job = jobs.get(job['id'])
        self.assertEqual((job['status'], job['error_kind'], job['error']), ('failed', 'restart', agent_jobs.RESTARTED))
        job = wait(jobs, jobs.retry(job['id'])['id'])
        self.assertEqual(job['status'], 'result', job)
        calls = self.calls('codex')[-1]['calls']
        self.assertIn({'method': 'thread/resume', 'params': {'threadId': THREAD}}, calls)
        self.assertNotIn('thread/start', [c.get('method') for c in calls])
        self.assertEqual([c['params']['input'][0]['text'] for c in calls if c.get('method') == 'turn/start'], [agent_jobs.CARRY_ON])
        self.assertEqual(job['url'], 'codex://threads/' + THREAD)

    def test_try_again_starts_over_from_the_brief_when_the_thread_is_gone(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
        jobs.finish(job['id'], 'failed', error=agent_jobs.RESTARTED, error_kind='restart')
        with patch.dict(os.environ, {'AJ_GONE': '1'}):
            job = wait(jobs, jobs.retry(job['id'])['id'])
        self.assertEqual(job['status'], 'result', job)
        calls = self.calls('codex')[-1]['calls']
        self.assertEqual([c.get('method') for c in calls if 'method' in c][:3], ['initialize', 'initialized', 'thread/start'])
        self.assertEqual([c['params']['input'][0]['text'] for c in calls if c.get('method') == 'turn/start'], ['Write out.txt'])

    def test_the_codex_link_opens_the_thread_on_this_computer_from_other_devices(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'codex', 'Write out.txt')['id'])
        self.assertIsNone(job['url_elsewhere'])  # the Codex app here has no remote connections
        codex = Path(os.environ['HOME']) / '.codex'
        codex.mkdir()
        import sqlite3
        with sqlite3.connect(codex / 'state_5.sqlite') as db:
            db.execute('CREATE TABLE remote_control_enrollments(websocket_url TEXT, account_id TEXT, app_server_client_name TEXT, server_id TEXT, '
                       'environment_id TEXT, server_name TEXT, updated_at INTEGER, remote_control_enabled INTEGER)')
            db.execute("INSERT INTO remote_control_enrollments VALUES('wss://x', 'acct', 'Codex Desktop', 'srv', 'env_0123abcd', 'desk', 1, 1)")
        agent_jobs._HOST.update(at=None, found=None)
        job = jobs.get(job['id'])
        self.assertEqual(job['url'], 'codex://threads/' + THREAD)  # on this computer itself
        self.assertEqual(job['url_elsewhere'], 'codex://threads/' + THREAD + '?hostId=remote-control%3Aenv_0123abcd')

    def test_a_job_that_takes_too_long_stops(self):
        jobs = self.jobs()
        jobs.timeout = 1
        job = wait(jobs, jobs.start(self.sid, 'claude', 'sleep now')['id'])
        self.assertEqual((job['status'], job['error_kind']), ('failed', 'timeout'))

    def test_codex_that_does_nothing_stops_with_the_limit_as_set(self):
        jobs = self.jobs()
        jobs.timeout = 1
        job = wait(jobs, jobs.start(self.sid, 'codex', 'hang')['id'], seconds=30)
        self.assertEqual((job['status'], job['error_kind']), ('failed', 'timeout'))
        self.assertEqual(job['error'], 'Codex did nothing for a minute, so it was stopped')

    def test_codex_that_keeps_working_past_its_limit_runs_on(self):
        jobs = self.jobs()
        jobs.timeout = 1
        job = wait(jobs, jobs.start(self.sid, 'codex', 'busy with out.txt')['id'], seconds=30)  # 1.8 s of work, a 1 s limit
        self.assertEqual((job['status'], job['summary']), ('result', 'Wrote out.txt.'), job)
        with patch.object(agent_jobs, 'RUN_MAX', 1):  # and never past the cap in all
            jobs.set_outcome(job['id'], 'done')
            job = wait(jobs, jobs.start(self.sid, 'codex', 'busy with out.txt')['id'], seconds=30)
        self.assertEqual((job['status'], job['error']), ('failed', 'It ran longer than its 1-hour limit, so it was stopped'))

    def test_after_a_restart_codex_keeps_the_limit_it_had(self):
        """The Machine restarted 27 minutes into a 30-minute limit: it follows the turn with the same limits, so it
        neither says "2-minute limit" nor stops a turn that is still working (the cap counts from its start)."""
        jobs = self.jobs()
        jobs.timeout = 30 * 60
        with patch.object(jobs, 'launch'):
            job = jobs.start(self.sid, 'codex', 'Write out.txt')
        started = (agent_jobs.dt.datetime.now(agent_jobs.dt.timezone.utc) - agent_jobs.dt.timedelta(minutes=27)).isoformat()
        with self.store.connect() as db:
            db.execute("UPDATE agent_jobs SET status='running',session_id=?,started_at=? WHERE id=?", (THREAD, started, job['id']))
        seen = {}
        class Runner(agent_jobs.AppServerCodex):
            def rejoin(self, job, live, transcript, timeout, on_progress, procs):
                seen.update(timeout=timeout, started=job['started_at'])
                return THREAD, 'Done after the restart.'
        with patch.object(jobs, 'runner', lambda row: Runner('codex')):
            jobs.rejoin(job_row(jobs, job['id']), {'unit': 'u', 'port': 1, 'token': 't'})
        self.assertEqual(seen, {'timeout': 30 * 60, 'started': started})
        self.assertEqual(jobs.get(job['id'])['status'], 'result')
        dog = agent_jobs.Watchdog({}, 30 * 60, agent_jobs.epoch(started), lambda kind: None)
        dog.cancel()
        self.assertAlmostEqual(dog.until, agent_jobs.epoch(started) + agent_jobs.RUN_MAX, delta=1)

    def test_the_codex_app_cannot_open_a_thread_while_this_machine_runs_its_turn(self):
        jobs = self.jobs()
        job = jobs.start(self.sid, 'codex', 'hang')
        for _ in range(200):
            job = jobs.get(job['id'])
            if job['url']:
                break
            time.sleep(0.05)
        self.assertEqual((job['status'], job['url'], job['opens_later']), ('running', 'codex://threads/' + THREAD, True))
        self.assertEqual((job['app'], job['app_name']), ('Open in Codex', 'Codex'))
        jobs.cancel(job['id'])
        self.assertFalse(wait(jobs, job['id'])['opens_later'])

    def test_codex_runs_in_a_unit_of_its_own_so_a_restart_of_the_machine_does_not_stop_it(self):
        def token_hash():
            run = next(c for c in self.calls('systemd-run'))
            return run['args'][run['args'].index('--ws-token-sha256') + 1]
        server = FakeWsAppServer(token_hash)
        self.addCleanup(server.close)
        with patch.dict(os.environ, {'AJ_WS_PORT': str(server.port)}), patch.object(agent_jobs, 'can_detach', lambda: True), \
                patch.object(agent_jobs, 'own_unit', lambda: 'personal-assistant.service'):
            jobs = self.jobs()
            job = jobs.start(self.sid, 'codex', 'Write out.txt')
            self.assertTrue(server.started.wait(20))
            run = self.calls('systemd-run')[0]['args']
            # The service's own hardening and environment carry over; values never go on the command line.
            for prop in ('NoNewPrivileges=yes', 'PrivateTmp=yes', 'UMask=0077'):
                self.assertIn('--property=' + prop, run)
            self.assertIn('--setenv=PATH', run)
            self.assertFalse([a for a in run if a.startswith('--setenv=') and '=' in a[len('--setenv='):]])
            self.assertFalse([a for a in run if a.startswith('--setenv=INVOCATION_ID')])
            self.assertEqual(run[run.index('--') + 2:run.index('--') + 7], ['app-server', '--listen', 'ws://127.0.0.1:0', '--ws-auth', 'capability-token'])
            folder = Path(self.tmp.name) / 'agent-jobs' / job['id']
            live = json.loads((folder / 'app-server.json').read_text())
            self.assertNotIn(live['token'], json.dumps(run))  # only its hash
            self.assertEqual(stat.S_IMODE((folder / 'app-server.json').stat().st_mode), 0o600)
            with self.assertRaises(OSError):
                agent_jobs.AppSocket(server.port, 'not-the-token')
            # The Machine restarts while the turn runs on in its unit: the new service follows it to its end.
            again = self.jobs()
            again.recover()
            job = wait(again, job['id'])
        self.assertEqual((job['status'], job['summary']), ('result', 'Done after the restart.'), job)
        self.assertIn({'method': 'thread/resume', 'params': {'threadId': THREAD}}, server.calls)
        self.assertEqual([c['method'] for c in server.calls].count('turn/start'), 1)  # not started over
        self.assertIn(['--user', 'stop', '--no-block', live['unit']], [c['args'] for c in self.calls('systemctl')])

    def test_a_restart_fails_running_jobs_and_restarts_waiting_ones(self):
        jobs = self.jobs()
        with patch.object(jobs, 'launch'):
            job = jobs.start(self.sid, 'claude', 'Summarize')
        with self.store.connect() as db:
            db.execute("UPDATE agent_jobs SET status='running' WHERE id=?", (job['id'],))
        with patch.object(jobs, 'launch') as launch:
            jobs.recover()
        self.assertEqual(jobs.get(job['id'])['error_kind'], 'restart')
        self.assertEqual(jobs.get(job['id'])['error'], agent_jobs.RESTARTED)  # says why, and what Try again does
        launch.assert_not_called()

    def test_codex_that_died_by_itself_is_not_blamed_on_a_restart(self):
        for up, kind in ((0, 'restart'), (10 ** 9, 'failed')):  # the computer itself started again meanwhile, or not
            with self.subTest(up=up):
                jobs = self.jobs()
                with patch.object(jobs, 'launch'):
                    job = jobs.start(self.sid, 'codex', 'Write out.txt')
                with self.store.connect() as db:
                    db.execute("UPDATE agent_jobs SET status='running',session_id=?,started_at=? WHERE id=?", (THREAD, agent_jobs.now(), job['id']))
                folder = Path(self.tmp.name) / 'agent-jobs' / job['id']
                folder.mkdir(parents=True, exist_ok=True)
                (folder / agent_jobs.SERVER_FILE).write_text(json.dumps({'unit': 'the-machine-job-x.service', 'port': 1, 'token': 't' * 32}))
                with patch.object(agent_jobs, 'unit_active', lambda unit: False), patch.object(agent_jobs, 'stop_unit', lambda unit: None), \
                        patch.object(agent_jobs, 'booted_since', lambda at: not up):
                    jobs.recover()
                job = jobs.get(job['id'])
                self.assertEqual((job['status'], 'restarted' in job['error']), ('failed', kind == 'restart'), job['error'])
                jobs.set_outcome(job['id'], 'done')

    def test_codex_that_dies_once_followed_again_is_not_blamed_on_the_restart(self):
        runner, sent = agent_jobs.AppServerCodex('codex'), iter([{}, {'thread': {'turns': [{'status': 'inProgress'}]}}])
        state, log = {'error': '', 'summary': '', 'status': ''}, unittest.mock.Mock()
        log.name = str(Path(self.tmp.name) / 'turn-1.jsonl')
        for lost, kind in ((EOFError, 'failed'), (None, 'restart')):
            def call(method, params, lost=lost):
                if lost is None:
                    raise EOFError
                return next(sent)
            with self.subTest(kind=kind), patch.object(runner, 'rpc', lambda *a: (None, call, lambda: None, unittest.mock.Mock(side_effect=lost))):  # noqa: B023
                with self.assertRaises(agent_jobs.Stopped) as stop:
                    runner.follow(unittest.mock.Mock(), None, log, state, {'session_id': THREAD}, lambda line: None, 60)
                self.assertEqual((stop.exception.kind, 'restarted' in str(stop.exception)), (kind, kind == 'restart'))

    def test_the_brief_and_result_are_sealed_at_rest(self):
        jobs = self.jobs()
        job = wait(jobs, jobs.start(self.sid, 'claude', 'Summarize the card into summary.md')['id'])
        import sqlite3
        raw = sqlite3.connect(self.config['database']).execute('SELECT brief,summary,diff FROM agent_jobs WHERE id=?', (job['id'],)).fetchone()
        self.assertTrue(all(isinstance(v, bytes) for v in raw), raw)

    def test_dashboard_only_and_marking_the_card_done_closes_the_job(self):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {'accounts': []}
        app.agents = self.jobs()
        with self.assertRaisesRegex(ValueError, 'from the dashboard'):
            app.action('agent_send', {'suggestion_id': self.sid, 'tool': 'claude', 'brief': 'x'})
        job = wait(app.agents, app.action('agent_send', {'suggestion_id': self.sid, 'tool': 'claude', 'brief': 'Summarize'}, owner_dashboard=True)['id'])
        status = {'suggestions': [{'id': self.sid}]}
        with self.store.connect() as db:
            app.agents.annotate(db, status['suggestions'])
        self.assertEqual(status['suggestions'][0]['agent_job']['status'], 'result')
        app.store.decide(self.sid, 'complete', '', 'd1', 'dashboard')
        app.agents.card_closed(self.sid)
        self.assertEqual(app.agents.get(job['id'])['outcome'], 'done')
        self.assertIn('agent_send', machine_actions.OWNER_ACTIONS)



class AgentSettings(unittest.TestCase):
    def test_a_hosted_owner_pairs_a_claude_session_and_a_codex_environment(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / 'config.json'
        path.write_text(json.dumps({'database': 'x', 'accounts': [], 'manage_url': 'https://app.example.test/machine', 'other': 1}, indent=2) + '\n')
        app = object.__new__(machine_main.App)
        app.config_path, app.config = path, json.loads(path.read_text())
        self.assertIn('set_agents', machine_actions.OWNER_ACTIONS)
        codex_home = Path(tmp.name) / 'codex'
        with patch.dict(os.environ, {'CODEX_HOME': str(codex_home)}):
            self.assertIsNone(app.agents_view())  # hosted, nothing to do with code yet: out of sight
            codex_home.mkdir()
            (codex_home / 'auth.json').write_text('{}')
            self.assertIsNotNone(app.agents_view())  # Codex connected: now it means something
        app.config['accounts'] = [{'id': 'acme-github', 'service': 'github'}]
        view = app.agents_view()
        self.assertEqual((view['claude_session'], view['connector'], view['saveable']), ('', 'https://app.example.test/mcp', True))
        with self.assertRaises(ValueError):
            app.set_agents({'claude_session': 'not a session'})
        saved = app.set_agents({'claude_session': 'https://claude.ai/code/session_01AbCdEfGh1234', 'device': 'Laptop', 'codex_env': 'env_123'})
        self.assertEqual((saved['claude_session'], saved['device'], saved['codex_env']), ('session_01AbCdEfGh1234', 'Laptop', 'env_123'))
        written = json.loads(path.read_text())
        self.assertEqual(written['agents'], {'claude': {'place': 'remote', 'session': 'session_01AbCdEfGh1234', 'device': 'Laptop'},
                                             'codex': {'place': 'cloud', 'env': 'env_123'}})
        self.assertEqual(written['other'], 1)
        app.set_agents({'codex_env': 'env_123'})
        self.assertEqual(json.loads(path.read_text())['agents']['claude'], {})
        # A Machine on the owner's own computer with nothing remote set: no such settings (its local CLIs are used)
        app.config = {'accounts': []}
        self.assertIsNone(app.agents_view())


class TaskFirstBrief(unittest.TestCase):
    """The job a card hands to Claude Code or Codex leads with the card's next step (its Needs you line), not its latest
    chat reply; the owner's note follows word for word; the source email's full text is in the job folder."""
    NEEDS = 'add the agreed Listly link to your agency lead-generation article'
    REPLY = 'Yes, you still need to add the link: their last email confirms position 6 once the link is live.'
    NOTE = 'Do I still need to add the link?'
    MAIL = ('Hi,\n\nHere is the final entry for the list. We are happy to take position 6.\n\n'
            'Link to use: https://listly.example/agencies\n\nThanks, Robin')

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.store = machine_main.Store(root / 'events.sqlite', protect=True)
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': '2026-10-22T09:00:00+00:00',
                                             'title': 'Final entry for the agency list', 'body': self.MAIL, 'deleted': False,
                                             'metadata': {'from': 'Robin Vendor <robin@listly.example>', 'to': 'me@example.com', 'thread_id': 't1',
                                                          'labels': ['INBOX'], 'source_url': 'https://mail.google.com/mail/u/0/#all/t1'}}])
        with self.store.connect() as db:
            event_id = db.execute('SELECT id FROM events').fetchone()[0]
        self.sid = self.store.suggest('listly', 'Listly sent the final entry and offers position 6', 'Robin sent the final entry.', [event_id])['id']
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',body=?,outcome=? WHERE id=?",
                       (self.REPLY, json.dumps({'state': 'needs_you', 'needs': self.NEEDS}), self.sid))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1',?,'other',?,'dashboard',?)",
                       (self.sid, self.NOTE, '2026-10-22T10:00:00+00:00'))
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('job1',?,'job1','ok',?)",
                       (self.sid, '2026-10-22T10:01:00+00:00'))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)',
                       ('job1', 'c1', 'assistant_signals', json.dumps({'action': 'prepare', 'args': {'suggestion_id': self.sid, 'body': self.REPLY}}),
                        '2026-10-22T10:01:30+00:00'))
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': [], 'database': str(root / 'events.sqlite')}
        self.config = {'database': str(root / 'events.sqlite'), 'accounts': [], 'agents': {}}

    def jobs(self):
        return agent_jobs.AgentJobs(self.store.connect, self.config, Path(self.tmp.name) / 'agent-jobs', card=self.app.agent_card)

    def test_a_failure_from_before_the_to_do_was_closed_is_no_news_once_it_reopens(self):
        jobs = object.__new__(agent_jobs.AgentJobs)
        jobs.config = {}
        with self.store.connect() as db:
            db.executescript(agent_jobs.SCHEMA)
            db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,error,error_kind,turns,created_at,updated_at,finished_at) "
                       "VALUES('aj1',?,'codex','local','failed','x','stopped','timeout',1,?,?,?)", (self.sid, *['2026-10-22T11:00:00+00:00'] * 3))

            def shown():
                card = {'id': self.sid}
                jobs.annotate(db, [card])
                return card.get('agent_job', {}).get('status')
            self.assertEqual(shown(), 'failed')
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d2',?,'complete','','dashboard','2026-10-22T12:00:00+00:00')", (self.sid,))
            self.assertIsNone(shown(), 'it was closed after that')
            db.execute("UPDATE agent_jobs SET status='result'")
            self.assertEqual(shown(), 'result', 'what it made stays')
            db.execute("UPDATE agent_jobs SET status='failed',finished_at='2026-10-22T13:00:00+00:00'")
            self.assertEqual(shown(), 'failed', 'one handed off after that')

    def test_the_task_comes_first_then_the_note_then_background(self):
        brief = self.jobs().draft(self.sid)['brief']
        lines = brief.splitlines()
        self.assertEqual(lines[0], 'Task: Add the agreed Listly link to your agency lead-generation article.')
        self.assertEqual(lines[2:4], ['My note on the to-do, as I wrote it:', self.NOTE])
        self.assertNotIn('What this is about', brief)
        # The latest chat reply is background, labeled so, after the task; never the lead.
        self.assertIn('So far (background only; the task above is what to do):', brief)
        self.assertIn('- The Machine answered: ' + self.REPLY, brief)
        self.assertGreater(brief.index(self.REPLY), brief.index('Task: '))
        self.assertEqual(brief.count(self.NOTE), 1)  # the note isn't repeated as a chat turn
        self.assertIn('- With: Robin Vendor <robin@listly.example> (email)', brief)
        self.assertIn('card/messages.md', brief)
        # Raw links come after the files, as a second reference only.
        self.assertGreater(brief.index('https://mail.google.com/'), brief.index('card/messages.md'))
        self.assertIn('Done looks like: the task above done', brief)
        self.assertTrue(lines[-1].startswith('- Leave anything that sends, publishes, pays or submits for me'))

    def test_the_folder_has_the_source_email_text(self):
        parts = self.app.agent_card(self.sid)
        jobs = self.jobs()
        jobs.prepare_folder('aj_0123456789abcdef', jobs.draft(self.sid)['brief'], parts)
        work = Path(self.tmp.name) / 'agent-jobs' / 'aj_0123456789abcdef' / 'work'
        text = (work / 'card/messages.md').read_text()
        self.assertIn(self.MAIL.strip(), text)  # the whole body, not a snippet
        self.assertIn('From: Robin Vendor <robin@listly.example>', text)
        self.assertIn('To: me@example.com', text)
        self.assertTrue((work / 'BRIEF.md').read_text().startswith('Task: Add the agreed Listly link'))

    def test_a_job_that_runs_elsewhere_carries_the_messages_newest_first(self):
        # Remote Claude Code and Codex cloud don't get the job folder: the source text travels in the job, under a cap.
        later = 'Robin again. ' + 'The banner size is 600 by 300. ' * 400
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'm2', 'kind': 'gmail.message', 'occurred_at': '2026-10-22T11:00:00+00:00',
                                             'title': 'One more thing', 'body': later, 'deleted': False,
                                             'metadata': {'from': 'Robin Vendor <robin@listly.example>', 'thread_id': 't1', 'labels': ['INBOX']}}])
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps(ids), self.sid))
        jobs = self.jobs()
        with patch.object(agent_jobs.AgentJobs, 'tools', lambda self: [{'id': 'codex', 'name': 'Codex', 'place': 'cloud'}]):
            brief = jobs.draft(self.sid)['brief']
        self.assertTrue(brief.startswith('Task: Add the agreed Listly link'))
        self.assertIn('The source messages, newest first, with their text', brief)
        self.assertNotIn('card/messages.md', brief)  # not a file it can read there
        self.assertLess(brief.index('### One more thing'), brief.index('### Final entry for the agency list'))
        self.assertIn('Robin again.', brief)
        self.assertRegex(brief, r'\(Cut here: \d+ more characters in the original\.\)')
        self.assertLessEqual(len(brief), agent_jobs.BRIEF_MAX)
        self.assertTrue(brief.splitlines()[-1].startswith('- Leave anything that sends, publishes, pays or submits for me'))
        # On this computer the folder has them, so the job only points there.
        with patch.object(agent_jobs.AgentJobs, 'tools', lambda self: [{'id': 'codex', 'name': 'Codex', 'place': 'local'}]):
            local = jobs.draft(self.sid)['brief']
        self.assertIn('card/messages.md', local)
        self.assertNotIn('Robin again.', local)
        # Many messages: the older ones that don't fit are named as left out.
        many = [{'title': f'Mail {n}', 'from': 'x@example.com', 'occurred_at': f'2026-10-{10 + n}', 'body': 'word ' * 600} for n in range(9)]
        text = agent_jobs.inline_messages(many, 7000)
        self.assertTrue(text.startswith('### Mail 8'))
        self.assertRegex(text, r'\(\d+ older messages left out here, to keep this short\.\)$')
        self.assertLessEqual(len(text), 7000)

    def test_long_background_leaves_room_for_the_full_instructions_and_limits(self):
        with self.store.connect() as db:
            for n in range(5):
                todo_context.add(db, self.sid, 'fixture', f'Private note {n}: ' + 'p' * 1484)
        parts = self.app.agent_card(self.sid)
        parts['drafts'] = [{'body': 'Draft text. ' * 500}] * 5
        parts['history'] = ['Earlier conversation. ' * 20] * 6
        parts['sources'] = [{**parts['sources'][0], 'body': 'Source message. ' * 800}]
        instructions = 'i' * 3999 + '.'
        jobs = self.jobs()
        limits = ('\n\nLimits:\n- You may read what you need and make or change files in this folder.\n'
                  '- If you rewrite the message prepared above, save only its new text (no To or Subject lines) in draft.md: '
                  'it replaces the draft on the to-do, which I check and send myself.\n'
                  + agent_jobs.draft_description_rule() + '\n'
                  '- Leave anything that sends, publishes, pays or submits for me: prepare it and say what is left.')
        for place in ('local', 'device', 'cloud'):
            with (self.subTest(place=place), patch.object(jobs, 'card', return_value=parts),
                  patch.object(jobs, 'tools', return_value=[{'id': 'codex', 'name': 'Codex', 'place': place}]),
                  patch.object(jobs, 'launch') as launch):
                brief = jobs.draft(self.sid)['brief']
                self.assertTrue(brief.endswith(limits))
                job = jobs.start(self.sid, 'codex', brief, note=instructions)
                prompt = launch.call_args.args[1]
                self.assertEqual(job['place'], place)
                self.assertLessEqual(len(prompt), agent_jobs.BRIEF_MAX)
                self.assertTrue(prompt.startswith(f'A note from me: {instructions}\n\nTask: {parts["task"]}\n'))
                self.assertIn('Done looks like: the task above done', prompt)
                self.assertTrue(prompt.endswith(limits))
                self.assertIn('Private background from me', prompt)
                self.assertIn('Private note 0:', prompt)
                self.assertIn('Draft text.', prompt)
                self.assertIn('card/messages.md' if place == 'local' else 'Source message.', prompt)
                with self.store.connect() as db:
                    db.execute("UPDATE agent_jobs SET status='result' WHERE id=?", (job['id'],))

    def test_the_task_follows_the_card(self):
        row = {'status': 'prepared', 'title': 'Pick a venue', 'outcome': json.dumps({'state': 'needs_you', 'needs': 'which venue do we book?'})}
        self.assertEqual(machine_cards.card_task(row), 'Help me answer this: Which venue do we book?')
        row['outcome'] = json.dumps({'state': 'your_step', 'step': 'submit'})
        self.assertEqual(machine_cards.card_task(row), 'Check that everything is ready for me to submit, and fix what isn’t.')
        self.assertEqual(machine_cards.card_task({'status': 'pending', 'title': 'Sum up the quarterly numbers'}), 'Sum up the quarterly numbers.')
        blocked = {'status': 'accepted', 'title': 'X', 'preparation_status': 'blocked', 'preparation_reason': 'Which account should pay?'}
        self.assertEqual(machine_cards.card_task(blocked), 'Help me answer this: Which account should pay?')

if __name__ == '__main__':
    unittest.main()
