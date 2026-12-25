"""An engine's own time, with a model that answers at once: no tokens, no app. For our engine and pi's host alike.

    python3 evals/own-loop/speed.py --engine PROGRAM | --pi FOLDER [--runs 20]

- to model: from handing the run over to its first byte at the model
- next call: from handing over a tool's answer to the next request at the model
- four at once: the slowest `to model` when four start together
- cpu of a run: the engine's own CPU time for one run of four model calls, over many
- memory: what the engine holds idle, and with `--many` runs waiting on the model at once
- stop: from saying stop to hearing that it ended, with the model busy"""
import argparse
import http.server
import json
import os
import statistics
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from machine.engine import gate, host  # noqa: E402

INSTRUCTIONS = 'Rules of the house, one by one. ' * 1000  # 32,000 characters, about what a Do it has
BUDGET = {'to model': 20, 'next call': 10, 'four at once': 50, 'stop': 100}  # ms at the 95th percentile, for our engine


class Model:
    def __init__(self):
        self.at, model = {}, self

        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version = 'HTTP/1.1'

            def log_message(self, *a):
                pass

            def do_POST(self):
                came = time.monotonic()
                body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                texts = json.dumps(body['input'])
                run = texts.split('job=')[1].split(' ')[0]
                model.at.setdefault(run, []).append(came)
                if 'slow' in run:
                    time.sleep(3)
                n = len(model.at[run])
                item = ({'type': 'function_call', 'id': f'fc{n}', 'call_id': f'c{n}', 'status': 'completed', 'name': gate.NAME, 'arguments': '{"action":"status"}'} if n < 4 else
                        {'type': 'message', 'id': 'm', 'role': 'assistant', 'status': 'completed', 'content': [{'type': 'output_text', 'text': 'Done.', 'annotations': []}]})
                answer = {'id': 'r', 'object': 'response', 'created_at': 1, 'model': 'm', 'output': [item], 'status': 'completed', 'usage': {'input_tokens': 9, 'output_tokens': 9, 'total_tokens': 18}}
                events = [{'type': 'response.created', 'response': {**answer, 'output': []}}, {'type': 'response.output_item.added', 'output_index': 0, 'item': item},
                          {'type': 'response.output_item.done', 'output_index': 0, 'item': item}, {'type': 'response.completed', 'response': answer}]
                data = ''.join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events).encode()
                try:
                    self.send_response(200)
                    self.send_header('Content-Type', 'text/event-stream')
                    self.send_header('Content-Length', str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
                except OSError:
                    pass  # stopped meanwhile
        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()


class One:
    """One run by hand: its times."""

    def __init__(self, engine, model, name):
        self.engine, self.name, self.answered, self.over = engine, name, [], threading.Event()
        self.begun = time.monotonic()
        engine.start(name, {'route': {'base_url': f'http://127.0.0.1:{model.server.server_port}/v1', 'key': 'k', 'model': 'm', 'window': 200000}, 'instructions': INSTRUCTIONS,
                            'items': [], 'message': f'job={name} ' + 'The to-do and its mails. ' * 1200, 'tools': [gate.TOOL], 'cache_key': 'k', 'seconds': 60, 'session': name}, self.hear)

    def hear(self, said):
        if said['type'] == 'call':
            self.answered.append(time.monotonic())
            self.engine.send({'type': 'result', 'run': self.name, 'call': said['call'], 'output': 'x' * 4000})
        elif said['type'] == 'done':
            self.ended, self.status = time.monotonic(), said['status']
            self.over.set()


def used(engine):
    """(CPU seconds so far, MB held) of the engine's program."""
    proc = Path(f'/proc/{engine.proc.pid}')
    ticks = proc.joinpath('stat').read_text().rsplit(')', 1)[1].split()
    held = sum(int(line.split()[1]) for line in proc.joinpath('smaps_rollup').read_text().splitlines() if line.startswith(('Pss:', 'SwapPss:')))
    return (int(ticks[11]) + int(ticks[12])) / os.sysconf('SC_CLK_TCK'), round(held / 1024, 1)


def measure(engine, runs, many=8):
    model, ms = Model(), {name: [] for name in BUDGET}

    def finished(one, status='ok'):
        if not one.over.wait(60) or one.status != status:
            raise RuntimeError(f"{one.name}: {getattr(one, 'status', 'no end')}")
        return one
    finished(One(engine, model, 'warm'))
    for n in range(runs):
        one = finished(One(engine, model, f'one{n}'))
        at = model.at[one.name]
        ms['to model'].append(at[0] - one.begun)
        ms['next call'] += [there - answered for answered, there in zip(one.answered, at[1:])]
        four = [One(engine, model, f'four{n}-{k}') for k in range(4)]
        ms['four at once'].append(max(model.at[finished(one).name][0] - one.begun for one in four))
    for n in range(10):
        one = One(engine, model, f'slow{n}')
        while one.name not in model.at:
            time.sleep(0.005)
        said = time.monotonic()
        engine.send({'type': 'stop', 'run': one.name})
        ms['stop'].append(finished(one, 'aborted').ended - said)
    cpu = used(engine)[0]
    for n in range(50):
        finished(One(engine, model, f'cpu{n}'))
    each = 1000 * (used(engine)[0] - cpu) / 50
    idle = used(engine)[1]
    waiting = [One(engine, model, f'slowmany{n}') for n in range(many)]
    while any(one.name not in model.at for one in waiting):
        time.sleep(0.01)
    busy = used(engine)[1]
    for one in waiting:
        engine.send({'type': 'stop', 'run': one.name})
        finished(one, 'aborted')
    own = {'cpu_ms_a_run': round(each, 1), 'memory_mb_idle': idle, 'memory_mb_a_waiting_run': round((busy - idle) / many, 2)}
    model.server.shutdown()
    model.server.server_close()
    return {**own, **{name: {'median': round(1000 * statistics.median(times), 1), 'p95': round(1000 * sorted(times)[int(0.95 * (len(times) - 1))], 1)} for name, times in ms.items()}}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--engine')
    p.add_argument('--pi')
    p.add_argument('--node', default='node')
    p.add_argument('--runs', type=int, default=20)
    p.add_argument('--many', type=int, default=8)
    a = p.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        command = [a.engine] if a.engine else [a.node, str(Path(__file__).parent / 'pi/host.mjs'), a.pi, folder]
        engine = host.Host(command, {} if a.engine else {'HOME': folder, 'PATH': os.environ['PATH'], 'PI_OFFLINE': '1', 'PI_SKIP_VERSION_CHECK': '1', 'PI_CODING_AGENT_DIR': folder})
        begun = time.monotonic()
        engine.running()
        ready = round(1000 * (time.monotonic() - begun), 1)
        print(json.dumps({'side': 'own' if a.engine else 'pi', 'ready_ms': ready, **measure(engine, a.runs, a.many)}))
        engine.close()


if __name__ == '__main__':
    main()
