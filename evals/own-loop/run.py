"""One arm of the comparison, on the server under test: each case's Do it on a fresh made-up Machine, through the app's own
steps (App.preparation_step and preparation_gateway), so only what runs the agent differs. README.md has the rules.

    python3 evals/own-loop/run.py --arm own|pi|openclaw --relay http://127.0.0.1:18080 --home DIR --openclaw DIR --out FILE [--only a01]

- own: our engine (engine/, Rust, built: --engine) with the app's half in this process (`own_loop` on).
- pi: the same app half and line protocol, with pi's engine in one long-lived host (pi/) instead of ours.
- openclaw: a real Gateway with our plugin, started once and kept, reached through helpers/ as the app does. Its tools are
  limited to assistant_signals and read, the two every side has, given to the model as they are (tools.toolSearch off). --tools full is
  what hosted Machines have: every tool, ours and most others behind OpenClaw's own tool search. --tools direct is that with
  ours kept out of the search, one setting.

Start it with a faked clock (Thursday 2026-12-10, 10:00 in Ghent: start.sh) so messages, app and Gateway agree on today."""
import argparse
import ctypes
import hmac
import http.server
import importlib.util
import json
import logging
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
if '--home' in sys.argv[:-1]:  # before the app is imported: its paths follow HOME
    os.environ['HOME'] = sys.argv[sys.argv.index('--home') + 1]
    os.umask(0o077)  # OpenClaw starts only in folders nobody else can write
    os.environ['TMPDIR'] = os.environ['HOME'] + '/tmp'
    Path(os.environ['TMPDIR']).mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location('one_turn_run', ROOT / 'evals/one-turn/run.py')
ot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ot)
logging.logAsyncioTasks = False  # Python 3.12 crashes looking the task up here: the app is loaded more than once in this process
TOKEN = 'made-up-token-for-this-eval'
LIMIT = 900  # seconds for one run
MODEL = 'gpt-6-luna'
KEPT = ('prepare', 'preparation_blocked', 'remember_fact', 'fix_source', 'routines', 'shop_search')  # the calls kept whole: what they save is the result


def post(url, value):
    with urllib.request.urlopen(urllib.request.Request(url, json.dumps(value).encode(), {'Content-Type': 'application/json'}), timeout=20) as r:
        return json.load(r)


def openclaw_json(a, work):
    """The same model entry as a hosted Machine's Included AI (agent custom_provider), at the relay."""
    key = work / 'model.key'
    key.write_text('made-up\n')
    key.chmod(0o600)  # OpenClaw reads no other
    provider = {'baseUrl': a.relay + '/v1', 'api': 'openai-responses', 'apiKey': {'source': 'file', 'provider': 'tm-included', 'id': 'value'},
                'models': [{'id': MODEL, 'name': MODEL, 'api': 'openai-responses'}]}
    folder = work / '.openclaw'
    folder.mkdir(exist_ok=True)
    (folder / 'openclaw.json').write_text(json.dumps({
        'agents': {'entries': {'main': {'name': 'main', 'workspace': str(work / 'workspace')}},
                   'defaults': {'workspace': str(work / 'workspace'), 'utilityModel': '', 'skipBootstrap': True, 'model': {'primary': 'included/' + MODEL}, 'models': {'included/' + MODEL: {}}}},
        'plugins': {'entries': {'personal-assistant-bridge': {'enabled': True, 'hooks': {'allowConversationAccess': True}}, 'skill-workshop': {'config': {'autonomous': {'mode': 'off'}}}},
                    'load': {'paths': [str(ROOT / 'openclaw-plugin')]}},
        'gateway': {'mode': 'local', 'port': a.port, 'bind': 'loopback', 'auth': {'mode': 'token', 'token': TOKEN}}, 'browser': {'enabled': False},
        'tools': {'allow': ['assistant_signals', 'read'], 'toolSearch': False} if a.tools == 'same' else {'profile': 'full', **(
            {'toolSearch': {'exclude': [{'source': 'openclaw', 'name': 'assistant_signals'}]}} if a.tools == 'direct' else {})}, 'memory': {'search': {'provider': 'none'}}, 'update': {'checkOnStart': False},
        'secrets': {'providers': {'tm-included': {'source': 'file', 'path': str(key), 'mode': 'singleValue'}}},
        'models': {'providers': {'included': provider}}}, indent=1))
    return folder / 'openclaw.json'


def skills_list(a, work):
    """OpenClaw's own answer on its skills, as the app keeps it next to its database (machine/skills/core.py Catalog); without it no run of ours begins."""
    program = Path(a.openclaw) / 'openclaw.mjs'
    said = subprocess.run([a.node, str(program), 'skills', 'list', '--json'], capture_output=True, text=True, timeout=300).stdout if program.exists() else '{"skills": []}'
    (work / 'data/skills-catalog.json').write_text(json.dumps({'at': 1, 'skills': json.loads(said)['skills']}))


class Service:
    """The endpoint the plugin calls (machine/web/handler.py, /api/action), for the case that runs now."""

    def __init__(self):
        self.app, service = None, self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_POST(self):
                from machine.runs import run_stamp
                request = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                try:
                    if not hmac.compare_digest(self.headers.get('Authorization', ''), 'Bearer ' + TOKEN):
                        raise ValueError('Not allowed')
                    with run_stamp.bound(request.get('args')):
                        status, value = 200, service.app.store.slack_named_out(service.app.action(request['action'], request.get('args', {})))
                except Exception as error:  # noqa: BLE001 - said to the caller, as the real endpoint does
                    words = str(error) if isinstance(error, ValueError) else f'Missing argument {error.args[0]}: add it and call again.' if isinstance(error, KeyError) and error.args else type(error).__name__
                    status, value = 400, {'error': words}
                data = json.dumps(value, default=str).encode()
                self.send_response(status)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(data)))
                self.end_headers()
                self.wfile.write(data)
        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.port = self.server.server_port
        threading.Thread(target=self.server.serve_forever, daemon=True).start()


def ends_with_us():
    """In the Gateway, before it starts: Linux ends it when this process does, also when that is killed. One left behind held the port for every later run."""
    ctypes.CDLL(None).prctl(1, signal.SIGTERM)


def gateway(a, work):
    node = a.node
    log = open(work / 'gateway.log', 'ab')
    proc = subprocess.Popen([node, '--max-old-space-size=2048', str(Path(a.openclaw) / 'dist/index.js'), 'gateway', '--port', str(a.port)],
                            env=dict(os.environ), cwd=work, stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True, preexec_fn=ends_with_us)
    begun = time.monotonic()
    while time.monotonic() - begun < 180:
        try:
            urllib.request.urlopen(f'http://127.0.0.1:{a.port}/health', timeout=2).read()
            return proc, time.monotonic() - begun
        except OSError:
            if proc.poll() is not None:
                break
            time.sleep(0.2)
    sys.exit('the Gateway did not start: ' + (work / 'gateway.log').read_text(errors='replace')[-1500:])


def memory(roots):
    """MB of these processes and all under them (PSS with what is swapped out: shared pages counted once)."""
    parents = {}
    for stat in Path('/proc').glob('[0-9]*/stat'):
        try:
            parents[int(stat.parent.name)] = int(stat.read_text().rsplit(')', 1)[1].split()[1])
        except (OSError, ValueError):
            pass
    group = set(roots)
    while more := {p for p, up in parents.items() if up in group} - group:
        group |= more
    total = 0
    for pid in group:
        try:
            total += sum(int(line.split()[1]) for line in Path(f'/proc/{pid}/smaps_rollup').read_text().splitlines() if line.startswith(('Pss:', 'SwapPss:')))
        except OSError:
            pass
    return round(total / 1024, 1)


def cpu_used(roots):
    """CPU seconds so far of these processes, all under them, and all that ended under them."""
    stats = {}
    for stat in Path('/proc').glob('[0-9]*/stat'):
        try:
            stats[int(stat.parent.name)] = [int(x) for x in stat.read_text().rsplit(')', 1)[1].split()[1:15]]
        except (OSError, ValueError):
            pass
    group = set(roots)
    while more := {p for p, s in stats.items() if s[0] in group} - group:
        group |= more
    return sum(sum(stats[p][10:14]) for p in group if p in stats) / os.sysconf('SC_CLK_TCK')


def one_run(app, sid, seen, say):
    """Follow the to-do's next run to its end through the app's own rounds. What came of it, with times. `seconds` holds
    the app's own wait between two status checks (up to 10 s); a run's real end is its last model answer, in the relay's calls.jsonl."""
    begun, status = time.monotonic(), None
    start = len(seen)
    while time.monotonic() - begun < LIMIT:
        app.preparation_step()
        with app.store.connect() as db:
            row = db.execute('SELECT status,error FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
        status = tuple(row) if row else None
        with app.store.connect() as db:
            left = db.execute('SELECT count(*) FROM preparation_runs WHERE suggestion_id=? AND finished_at IS NULL', (sid,)).fetchone()[0]
        if row and row['status'] not in ('queued', 'starting', 'running') and not left:
            break
        time.sleep(0.1)
    steps = seen[start:]
    return {'seconds': round(time.monotonic() - begun, 2), 'first_action': round(steps[0][0] - begun, 2) if steps else None, 'last_action': round(steps[-1][0] - begun, 2) if steps else None,
            'status': status, 'calls': [{'action': s[1], 'refused': s[2], **({'args': s[3]} if s[1] in KEPT else {})} for s in steps], 'say': say}


def run_case(A, a, case, work, service, roots, engine, again=0):
    with tempfile.TemporaryDirectory(dir=work) as folder:
        app, sid = ot.seed(A, case, folder)
        (work / 'workspace' / 'USER.md').write_text((Path(folder) / 'USER.md').read_text())
        shutil.rmtree(work / 'workspace/skills', ignore_errors=True)
        if (Path(folder) / 'skills').is_dir():  # where the start message says they are
            shutil.copytree(Path(folder) / 'skills', work / 'workspace/skills')
        app.config.update(openclaw_workspace=str(work / 'workspace'), one_turn_replies=False, own_loop=a.arm != 'openclaw', own_loop_browser=True, openclaw_config=str(work / '.openclaw/openclaw.json'),
                          openclaw_package_dir=a.openclaw, node=a.node, port=service.port, credentials={'api-token': str(work / 'data/api-token')}, app_dir=str(ROOT), **json.loads(a.config))
        app.status_helper = a.arm == 'openclaw'  # the kept Node helper is for asking the Gateway
        if engine:
            from machine.engine.runner import Runner
            from machine.engine.tools import tools_for
            app._own_loop = Runner(app, engine)
        (work / 'data/config.json').write_text(json.dumps(app.config))
        if engine:
            shutil.copy(work / 'data/skills-catalog.json', Path(app.config['database']).parent)
        seen, original = [], app.action

        def action(name, args, owner_dashboard=False):
            step = [time.monotonic(), name, '', args]
            if not name.startswith('preparation_') or name in ('preparation_blocked', 'preparation_history'):
                seen.append(step)
            try:
                return original(name, args, owner_dashboard)
            except Exception as error:
                step[2] = f'{type(error).__name__}: {error}'[:200]
                raise
        app.action = action
        service.app = app
        most, watcher, stop = [0.0], [0.0], threading.Event()

        def watch():
            while not stop.wait(0.5):
                most[0] = max(most[0], memory(roots()))
                watcher[0] = time.thread_time()
        threading.Thread(target=watch, daemon=True).start()
        out, results, given = [], [], a.tools  # what the model could use: OpenClaw's by its setting, ours by name, as the Kind gave them
        chat = [case['then']] if isinstance(case['then'], str) and case['then'] else case['then'] or []  # one message, or several in turn
        for n, said in enumerate(['', *chat]):
            post(a.relay + '/label', {'label': f"{a.arm + ('-' + a.tools if a.tools != 'same' else '')}:{case['key']}:{n}" + (f':again{again}' if again else '')})
            if n:
                app.store.decide(sid, 'other', said, f"chat-{case['key']}{n if n > 1 else ''}{'0' * 28}", 'dashboard')
            else:
                app.store.decide(sid, 'accept', '', 'eval-doit-' + case['key'], 'dashboard')
            beside, app_cpu, watched = cpu_used(roots()), time.process_time(), watcher[0]
            out.append(one_run(app, sid, seen, said))
            app_cpu = time.process_time() - app_cpu
            # The app's own (with this file's ten looks a second, without its memory watcher), and all it started: the
            # engine, or the Gateway and the helpers that ask it
            out[-1].update(cpu_app=round(app_cpu - (watcher[0] - watched), 2), cpu_beside=round(cpu_used(roots()) - beside - app_cpu, 2))
            if engine:
                last = list(app._own_loop.runs.values())[-1]
                given = sorted(tool['name'] for tool in tools_for(last.kind, last.switched))
                out[-1]['asked'], out[-1]['handed'] = last.asked, round(last.times['handed'] - last.times['request'], 4)
            with app.store.connect() as db:
                title = db.execute('SELECT title FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
            results.append({**ot.left(app, sid), 'title': title})
        stop.set()
        with app.store.connect() as db:
            facts = [r[0] for r in db.execute("SELECT text FROM facts WHERE source NOT LIKE 'notes:%'")]
            sent = db.execute('SELECT count(*) FROM action_jobs').fetchone()[0]
        return {'key': case['key'], 'run': again, 'arm': a.arm, 'runs': out, 'results': results, 'facts_kept': facts, 'sends': sent, 'memory_most': most[0], 'tools': given}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--arm', choices=('own', 'pi', 'openclaw'), required=True)
    p.add_argument('--relay', required=True)
    p.add_argument('--home', required=True)
    p.add_argument('--openclaw', required=True)
    p.add_argument('--node', default='/usr/bin/node')
    p.add_argument('--engine', help='our built engine')
    p.add_argument('--pi', help='the folder of @earendil-works/pi-coding-agent')
    p.add_argument('--port', type=int, default=18990)
    p.add_argument('--tools', choices=('same', 'full', 'direct'), default='same',
                   help='openclaw: only assistant_signals, every tool as in production, or that with ours given directly')
    p.add_argument('--config', default='{}', help='more settings of the made-up Machine, as JSON: one side of a round with a flag on')
    p.add_argument('--only', default='')
    p.add_argument('--cases', default='cases.json', help='cases2.json: the fresh ones, for repeated runs')
    p.add_argument('--runs', type=int, default=1, help='how often each case runs, one round after the other')
    p.add_argument('--part', default='0/1', help='1/3: every third run, from the second on, for runs side by side; each with its own --home, --port, --out and a name behind --relay (…:18080/b)')
    p.add_argument('--reserve', type=float, default=0, help='tokens (or dollars, when the relay stops at those) that must be left to begin a case')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    if os.environ.get('FAKETIME'):  # libfaketime 0.9.10 breaks Python's own sleep, not a wait
        time.sleep = lambda seconds: threading.Event().wait(seconds) and None
    work = Path(a.home)
    (work / 'workspace').mkdir(parents=True, exist_ok=True)
    (work / 'data').mkdir(exist_ok=True)  # as on a Machine: no run may read a file in the folder of its settings and keys
    (work / 'data/api-token').write_text(TOKEN)
    os.environ.update(HOME=str(work), OPENCLAW_WORKSPACE=str(work / 'workspace'), ASSISTANT_CONFIG=str(work / 'data/config.json'), OPENCLAW_DISABLE_BONJOUR='1')
    openclaw_json(a, work)
    service = Service()
    (work / 'data/config.json').write_text(json.dumps({'port': service.port, 'credentials': {'api-token': str(work / 'data/api-token')}, 'app_dir': str(ROOT)}))
    A = ot.pi.load()[0]
    proc, started = gateway(a, work) if a.arm == 'openclaw' else (None, 0)
    engine = None
    if a.arm != 'openclaw':  # started now, as a kept one would be there already
        from machine.engine import host
        (work / 'pi').mkdir(exist_ok=True)
        skills_list(a, work)
        engine = host.Host([a.engine] if a.arm == 'own' else [a.node, str(HERE / 'pi/host.mjs'), a.pi, str(work / 'pi')],
                           {} if a.arm == 'own' else {'HOME': str(work), 'PI_OFFLINE': '1', 'PI_SKIP_VERSION_CHECK': '1', 'PI_CODING_AGENT_DIR': str(work / 'pi')}, open(work / 'engine.log', 'ab'))
        begun = time.monotonic()
        proc, started = engine.running(), time.monotonic() - begun
    roots = lambda: [os.getpid()]  # the Gateway, an engine and the helpers are under this process
    out = Path(a.out)
    rows = json.loads(out.read_text()) if out.exists() else []
    done = {(r['key'], r.get('run', 0)) for r in rows}
    time.sleep(3)
    print('started', round(started, 3), 's; idle memory', memory(roots()), 'MB', flush=True)
    try:
        cases = json.loads((HERE / a.cases).read_text())
        part, parts = map(int, a.part.split('/'))
        turns = [(n, c) for n in range(a.runs) for c in cases if not a.only or c['key'] in a.only.split(',')]
        for again, case in turns[part::parts]:
            if (case['key'], again) in done:
                continue
            left = json.loads(urllib.request.urlopen(a.relay, timeout=20).read())
            if left['stopped'] or left['left'] < a.reserve:  # never a case that could be cut off in the middle
                print('stopped before', case['key'], left, flush=True)
                break
            row = run_case(A, a, case, work, service, roots, engine, again)
            rows.append({**row, 'engine_start': round(started, 3)})
            out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
            print(case['key'], *(f"{r['seconds']}s first={r['first_action']} last={r['last_action']} {r['status']} {[c['action'] + (' ! ' + c['refused'] if c['refused'] else '') for c in r['calls']]}" for r in row['runs']), 'mem', row['memory_most'], flush=True)
    finally:
        if proc:
            proc.send_signal(signal.SIGTERM)
            proc.wait(30)


if __name__ == '__main__':
    main()
