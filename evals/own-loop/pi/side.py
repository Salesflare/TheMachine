"""The app's half of the pi arm: the own loop's runner with pi's host (host.mjs) in the place of loop.py, model.py and
record.py. The tool gate, the instructions and the receipts are the own loop's, so only the engine differs."""
import json
import os
import subprocess
import threading
import time
from pathlib import Path

from machine.runtime import gate, loop
from machine.runtime.runner import Runner, instructions

SECONDS = loop.SECONDS


class Host:
    """The one host process and its lines."""

    def __init__(self, node, package, folder, route, log):
        folder = Path(folder)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'models.json').write_text(json.dumps({'providers': {route.provider: {
            'baseUrl': route.base_url, 'api': 'openai-responses', 'apiKey': route.key,
            'models': [{'id': route.model, 'contextWindow': route.window, 'maxTokens': loop.MAX_OUTPUT}]}}}))
        self.proc = subprocess.Popen([node, str(Path(__file__).parent / 'host.mjs'), str(package), str(folder)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=log, text=True, bufsize=1,
                                     env={**os.environ, 'PI_EVAL_MODEL': route.model, 'PI_OFFLINE': '1', 'PI_SKIP_VERSION_CHECK': '1', 'PI_CODING_AGENT_DIR': str(folder)})
        self.jobs, self.lock, self.ready = {}, threading.Lock(), threading.Event()
        threading.Thread(target=self.read, daemon=True).start()
        if not self.ready.wait(60):
            raise RuntimeError('pi did not start')

    def send(self, value):
        with self.lock:
            self.proc.stdin.write(json.dumps(value) + '\n')

    def read(self):
        for line in self.proc.stdout:
            said = json.loads(line)
            if said.get('ready'):
                self.ready.set()
            elif said.get('call'):
                threading.Thread(target=self.call, args=(said,), daemon=True).start()
            elif said.get('done'):
                self.jobs[said['done']]['end'](said)
        for job in list(self.jobs.values()):  # the host is gone: its runs are over
            job['end']({'status': 'lost', 'text': '', 'error': 'runtime_lost'})

    def call(self, said):
        job = self.jobs[said['job']]
        text = gate.call(job['act'], said['job'], job['session'], said['call'], said['name'], json.dumps(said['args']))
        self.send({'result': said['call'], 'text': text})


class PiRunner(Runner):
    def __init__(self, app, host):
        super().__init__(app)
        self.host = host

    def work(self, request, run):
        job, session, over, end = request['job_id'], request.get('session_job_id') or request['job_id'], threading.Event(), {}
        self.host.jobs[job] = {'act': self.act, 'session': session, 'end': lambda said: (end.update(said), over.set())}
        text = '\n\n'.join(t for t in (request.get('browsing_context'), request['message']) if t)
        self.host.send({'start': job, 'session': session, 'text': text, 'instructions': instructions(self.app.config, self.now().astimezone()), 'tool': gate.TOOL})
        deadline = time.monotonic() + SECONDS
        while not over.wait(0.1):
            if run['stop'].on or time.monotonic() > deadline:
                self.host.send({'stop': job})
                late = not run['stop'].on
                over.wait(10)
                end = {**end, 'status': 'timed_out' if late else 'aborted'}
                break
        run['result'] = loop.Result(end.get('status', 'error'), end.get('text', ''), end.get('error', ''), folds=end.get('compactions', 0))
        self.said(job, self.route(request), run['result'])
