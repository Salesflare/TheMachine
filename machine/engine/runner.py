"""Start, status and stop of a to-do's run in our own engine, with the requests and receipts of helpers/preparation-run.mjs."""
from __future__ import annotations

import hashlib
import logging
import queue
import socket
import threading
import time
from pathlib import Path

import timeutil
from machine import feature_flags
from machine.engine import finish, host, kinds, tools
from machine.engine.kinds import rules
from machine.engine.route import after, route
from machine.store import runtime_items

LOG = logging.getLogger('personal-assistant')
FLAG = 'own_loop'
OWNER_LIMIT = 40_000  # characters of USER.md, as the plugin gives (review-recovery.ts USER_MD_LIMIT)
ROOT = Path(__file__).resolve().parents[2]
LOST_SESSION = ('(Your earlier work on this to-do is no longer here: something in it was deleted, or it was long ago. Where the text below '
                'counts on it, look the to-do and its messages up first.)')


def instructions(config, now, kind=kinds.KINDS['preparation']):
    """The same for every run of a kind on a day, the date last, so the model's prompt cache holds it."""
    def part(path, heading, limit):
        try:
            text = path.read_text(encoding='utf-8').strip()
        except OSError:
            return ''
        return f'\n\n## {heading}\n' + (text if len(text) <= limit else text[:limit] + '\n[…shortened]')
    workspace = Path((config or {}).get('openclaw_workspace') or Path.home() / '.openclaw' / 'workspace').expanduser()
    parts = {'PREPARATION.md': (ROOT / 'PREPARATION.md', 'Preparation rules', 30_000), 'USER.md': (workspace / 'USER.md', 'About the owner (USER.md)', OWNER_LIMIT)}
    has = {tool['name'] for tool in tools.tools_for(kind)}
    return kind.who + ''.join(rules.fitting(part(*parts[name]), has) if name == 'PREPARATION.md' else part(*parts[name]) for name in kind.parts) + f'\n\nToday is {now:%A %Y-%m-%d} ({now.tzname()}).'


class Run:
    """One run as the app sees it (and machine/engine/tools: all of the first two lines). told: what the app wrote to it."""

    def __init__(self, job, session, kind, act, config=None, config_path='', told=()):
        self.job, self.session, self.kind, self.act = job, session, kind, act
        self.config, self.config_path, self.told = config, config_path, told
        self.before = ()  # the session's items from before this run
        self.stopped, self.done, self.over, self.lines = False, None, threading.Event(), queue.SimpleQueue()
        self.asked = []  # each model call: its times and tokens (engine/src/run.rs `asked`)
        self.times = {'request': time.monotonic()}  # and when it went to the engine, and its first call came back

    def end(self, said):
        self.done = self.done or said
        self.over.set()


class Runner:
    """The runs of this app. app: action(name, args), store and config, as App has them. engine: the program (host.Host)."""

    def __init__(self, app, engine=None, now=timeutil.clock):
        self.app, self.now, self.lock, self.runs = app, now, threading.Lock(), {}
        self.engine = engine or host.Host([str(host.program(app.config))])

    def takes(self, request):
        """Whether this request is ours: a to-do's start while the flag is on, and whatever is about a run we started."""
        if request.get('action') != 'start':
            return request.get('job_id') in self.runs or self.ran(request.get('job_id'))
        return (feature_flags.on(self.app.config, FLAG) and kinds.of(request.get('kind')) is not None and not request.get('attachments')
                and self.route(request) is not None)

    def tool_names(self, request):
        return {tool['name'] for tool in tools.tools_for(kinds.of(request.get('kind')))}

    def ran(self, job):
        with self.app.store.connect() as db:
            return runtime_items.known(db, job)

    def route(self, request):
        return route(self.app.config, request.get('provider'), request.get('model'), self.background(request))

    @staticmethod
    def background(request):
        """Whether nobody asked for this run: so unless the request says it. A ChatGPT plan needs the owner's second yes for it."""
        return request.get('background') is not False

    def handle(self, request):
        return getattr(self, request['action'])(request)

    def start(self, request):
        job, session, kind = request['job_id'], request.get('session_job_id') or request['job_id'], kinds.of(request.get('kind'))
        way = self.route(request)
        if way is None:  # its sign-in ended since takes()
            return {'run_id': job, 'status': 'unavailable', 'reason': 'runner_failed'}
        with self.lock:
            if job in self.runs:  # the same start twice is one run
                return {'run_id': job, 'status': 'admitted'}
            run = self.runs[job] = Run(job, session, kind, self.act, self.app.config, getattr(self.app, 'config_path', '') or '',
                                       (request['message'], request.get('browsing_context') or ''))
        kept = runtime_items.Record(self.app.store.connect, session, job, lambda: self.now().isoformat())
        before = run.before = kept.items()
        lost = LOST_SESSION if session != job and not before else None
        told = {'route': way.told(), 'session': session,
                'instructions': instructions(self.app.config, self.now().astimezone(), kind), 'items': before, 'tools': tools.tools_for(kind),
                'message': '\n\n'.join(t for t in (request.get('browsing_context'), lost, request['message']) if t),
                'cache_key': 'machine-' + hashlib.sha256(f"{socket.gethostname()} {self.app.config.get('database')}".encode()).hexdigest()[:24], 'seconds': kind.seconds, 'rounds': kind.rounds,
                'last': kind.last, 'fold': kind.fold, 'stream': kind.stream, 'routes': True}
        try:
            self.engine.start(job, told, lambda said: self.hear(run, said))
        except (OSError, RuntimeError) as error:
            LOG.error('engine start failed error=%s', type(error).__name__)
            with self.lock:
                del self.runs[job]
            return {'run_id': job, 'status': 'unavailable', 'reason': 'runner_failed'}  # nothing ran: tried again, as with a Gateway that is away
        run.times['handed'] = time.monotonic()
        threading.Thread(target=self.follow, args=(run, [way], kept, self.background(request)), name='engine-run', daemon=True).start()
        return {'run_id': job, 'status': 'admitted'}

    @staticmethod
    def hear(run, said):
        """On the one reader of all runs, so nothing here waits: not for the disk, not for a tool."""
        if said['type'] == 'done' and said['status'] != 'ok':
            run.end(said)  # stopped or broken: known at once, also with a tool still busy
        run.lines.put(said)

    def follow(self, run, ways, kept, background):
        """This run's lines in order: what to keep is kept before a call that comes after it is done. ways: its models so far."""
        lookups = []
        while True:
            said = run.lines.get()
            if said['type'] == 'items':
                kept.add(said['items'])
            elif said['type'] == 'fold':
                kept.fold(said['items'])
            elif said['type'] == 'asked':
                run.asked.append(said)
            elif said['type'] == 'call':
                run.times.setdefault('first_call', time.monotonic())
                call = threading.Thread(target=self.call, args=(run, said), name='engine-call', daemon=True)
                if tools.together(run, said['name'], said['arguments']):
                    call.start()
                    lookups.append(call)
                    continue
                while lookups:
                    lookups.pop().join()
                call.run()
            elif said['type'] == 'route':
                try:
                    way = after(self.app.config, ways, said['error'], background)
                except Exception as error:  # noqa: BLE001 - the run then ends with what went wrong, not here
                    LOG.error('engine route failed error=%s', type(error).__name__)
                    way = None
                ways += [way] if way else []
                self.engine.send({'type': 'route', 'run': run.job, 'route': way and way.told()})
            elif said['type'] == 'done':
                run.end(said)
                return self.said(run.job, ways[-1], said)

    def call(self, run, said):
        """A tool call: decided on and done here. Once the run is stopped or over, nothing of it is."""
        if run.stopped or run.done:
            return
        try:
            output = tools.call(run, said['call'], said['name'], said['arguments'])
        except Exception as error:  # noqa: BLE001 - a gate that breaks allows nothing
            LOG.error('engine call failed error=%s', type(error).__name__)
            output = '{"error": "The Machine could not check this step, so it was not done."}'
        end = finish.ends(run.kind, said['arguments'], output)
        self.engine.send({'type': 'result', 'run': run.job, 'call': said['call'], 'output': output, **({} if end is None else {'end': end})})

    def act(self, name, args):
        """An action as an agent's call gets it: Slack members by name, never their ids (machine/web/handler.py)."""
        return self.app.store.slack_named_out(self.app.action(name, args))

    def said(self, job, way, done):
        """What the run said and used, for The Machine's own record (run_record.said), as the plugin reports it."""
        self.app.action('preparation_run_said', {'job_id': job, 'provider': way.provider, 'model': way.model, 'tokens_in': done.get('tokens_in'),
                                                 'tokens_out': done.get('tokens_out'), 'text': [{'text': done['text']}] if done.get('text') else []})

    def status(self, request):
        job = request['job_id']
        run = self.runs.get(job)
        if run is None:  # the app started again since: nothing carries this run on
            return {'run_id': job, 'status': 'lost', 'error': 'runtime_lost', 'error_phase': 'runtime'}
        if run.done is None:
            return {'run_id': job, 'status': 'pending'}
        status = run.done['status']
        failed = {'timed_out': 'runtime_timeout', 'aborted': 'runtime_aborted', 'lost': 'runtime_lost', 'error': run.done.get('error') or 'runtime_error'}.get(status)
        return {'run_id': job, 'status': status, **({'error': failed, 'error_phase': 'model' if status == 'error' else 'runtime'} if failed else {})}

    def stop(self, request):
        run = self.runs.get(request['job_id'])
        if run is not None and run.done is None:
            run.stopped = True
            self.engine.send({'type': 'stop', 'run': request['job_id']})
            run.over.wait(5)
        return self.status(request)
