"""Everything that can go wrong on a ChatGPT plan where no OpenClaw is there to take over: the whole app with our own engine and a
made-up OpenAI, for every kind of work. Each time: nothing is lost, nothing is saved twice, nothing is sent, the owner reads
what is true, and the work goes on by itself where nothing is asked of them. The hours of a limit pass on a clock of the test's own.
REPEAT=10 runs each of them ten times."""
import contextlib
import datetime as dt
import json
import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import engine_program  # noqa: E402
import fake_openai  # noqa: E402
import timeutil  # noqa: E402
from machine import chatgpt_plan, main  # noqa: E402
from machine.credentials import own_chatgpt as own  # noqa: E402
from machine.engine import host, route  # noqa: E402
from machine.store import history as history_store  # noqa: E402
from model_fallback import PROMPT  # noqa: E402
from models import background_model  # noqa: E402
from test_engine_find_skills import ITEM, Importer  # noqa: E402
from test_engine_profile import DRAFT, SENT  # noqa: E402
from test_own_loop import FakeModel, calls, says  # noqa: E402

REPEAT = int(os.environ.get('REPEAT') or 1)
TOKENS, MODELS, ANSWERS = '/api/accounts/oauth/token', '/v1/models', '/v1/responses'
LIMIT = (429, {'error': {'code': chatgpt_plan.LIMIT, 'message': 'made up'}})
KINDS = tuple(os.environ.get('KINDS', 'todo chat review batch notes profile skills routine').replace(',', ' ').split())
REAL_TIME, REAL_MONOTONIC = time.time, time.monotonic
RULE = 'I only send contracts as PDF, never as Word files.'


class Clock:
    """The app's time: the real one, moved on by jumps."""

    def __init__(self, test):
        self.ahead = 0.0
        test.enterContext(mock.patch('time.time', lambda: REAL_TIME() + self.ahead))
        test.enterContext(mock.patch('time.monotonic', lambda: REAL_MONOTONIC() + self.ahead))
        for each in list(vars(own).values()):  # these took the real clock as their default when they were read in
            given = getattr(each, '__defaults__', None)
            if given and REAL_TIME in given:
                test.enterContext(mock.patch.object(each, '__defaults__', tuple((lambda: time.time()) if d is REAL_TIME else d for d in given)))
        test.addCleanup(timeutil.pin, None)
        self.tick()

    def tick(self):
        timeutil.pin(dt.datetime.fromtimestamp(REAL_TIME() + self.ahead, dt.timezone.utc))

    def jump(self, seconds):
        self.ahead += seconds
        self.tick()


class OpenAI(fake_openai.FakeOpenAI):
    """Answers by what the call holds. `wrong(n)`: what goes wrong with the n-th model call, or None."""

    def __init__(self, bench):
        super().__init__(now=lambda: time.time())
        self.bench, self.wrong, self.asked, self.answered, self.slow = bench, lambda n: None, [], 0, 0
        self.models = [{'slug': name, 'display_name': name, 'visibility': 'list'} for name in ('gpt-6.2-sol', 'gpt-6.1-sol', 'gpt-6-luna')]

    def answer(self, path, raw, headers):
        if path != ANSWERS:
            return super().answer(path, raw, headers)
        body = json.loads(raw)
        with self.lock:
            self.asked.append(body)
            n = len(self.asked)
        wrong = self.wrong(n)
        if wrong == 'token':  # OpenAI ended this access token before its hour
            self.good.clear()
        elif wrong:
            return *wrong, 'application/json'
        if headers.get('Authorization', '').removeprefix('Bearer ') not in self.good:
            return 401, {'detail': 'no'}, 'application/json'
        with self.lock:
            self.answered += 1
        if self.slow:
            time.sleep(self.slow)
        return 200, stream(self.bench.said(body)), 'text/event-stream'


def stream(items):
    lines = []
    for item in items:
        if item['type'] == 'message':
            lines.append({'type': 'response.output_text.delta', 'delta': item['content'][0]['text']})
        lines.append({'type': 'response.output_item.done', 'item': item})
    lines.append({'type': 'response.completed', 'response': {'output': items, 'usage': {'input_tokens': 100, 'output_tokens': 5}}})
    return ''.join(f'data: {json.dumps(line)}\n\n' for line in lines).encode()


class Bench:
    """One Machine with one piece of work of this kind."""
    PRIMARY, server, LONG = 'openai/gpt-6.2-sol', OpenAI, 0.3  # LONG: seconds an answer can take; tests/test_plan_failures_claude.py has it on Claude

    def __init__(self, test, kind, included=False, begin=True):
        self.test, self.kind, self.clock = test, kind, Clock(test)
        self.folder = Path(test.enterContext(tempfile.TemporaryDirectory()))
        self.openai = self.server(self)
        self.included = included
        test.addCleanup(self.openai.close)
        self.reach()
        self.azure = FakeModel(*[lambda handler, body: self.said(body)] * 500)
        test.addCleanup(self.azure.close)
        (self.folder / 'key').write_bytes(b'k' * 32)
        (self.folder / 'key').chmod(0o600)
        (self.folder / 'azure').write_text('fake-key\n')
        (self.folder / 'USER.md').write_text('Robin likes short mails.')
        (self.folder / 'skills-catalog.json').write_text('{"skills": []}')
        ref = {'source': 'file', 'provider': 'k', 'id': 'value'}
        (self.folder / 'openclaw.json').write_text(json.dumps({
            'gateway': {'auth': {'mode': 'token', 'token': 'made-up'}},
            'agents': {'defaults': {'model': {'primary': self.PRIMARY, 'fallbacks': ['included/gpt-6-luna'] if included else []}, 'thinkingDefault': 'low'}},
            'secrets': {'providers': {'k': {'source': 'file', 'mode': 'singleValue', 'path': str(self.folder / 'azure')}}},
            'models': {'providers': {'included': {'api': 'openai-responses', 'baseUrl': self.azure.route.base_url, 'apiKey': ref,
                                                  'models': [{'id': 'gpt-6-luna', 'contextWindow': 200_000}]}}} if included else {}}))  # else the AI's own check looks whether that one could stand in
        self.config = {'openclaw_off': os.environ.get('OPENCLAW') != 'on', 'openclaw': '/nonexistent', 'ai_settings': str(self.folder / 'openclaw.json'), 'openclaw_config': str(self.folder / 'openclaw.json'),
                       'openclaw_workspace': str(self.folder), 'openclaw_state': str(self.folder / 'none.sqlite'),
                       'own_loop': True, 'own_loop_browser': True, 'own_loop_kinds': ['preparation', 'once', 'review', 'batch_review', 'profile', 'skills', 'routine'],
                       'database': str(self.folder / 'events.sqlite'), 'engine': test.program, 'timezone': 'Europe/Brussels',
                       'credential_broker_dir': str(self.folder / 'vault'), 'credential_broker_key': str(self.folder / 'key'), 'history_notes_channels': True,
                       'accounts': [{'id': 'work', 'service': 'gmail', 'kind': 'gmail', 'transport': 'gog', 'client': 'made-up', 'email': 'robin@acme.example', 'boundary': 'work:Acme'}],
                       'review_worker': {'enabled': kind in ('review', 'batch'), 'gap_seconds': 0, 'timeout_seconds': 1500, 'min_signals': 1}}
        self.config.update(self.more())
        own._vaults.clear()
        own._unsaved.clear()
        chatgpt_plan.forget()
        self.sign_in()
        self.sid, self.app = None, None
        self.start()
        if begin:
            self.begin()

    def reach(self):
        self.test.enterContext(mock.patch.object(own, 'send', self.openai.open))
        way = route.PROVIDERS['openai']
        self.test.enterContext(mock.patch.dict(route.PROVIDERS, openai=(way[0], self.openai.home + '/v1', way[2])))

    def more(self):
        return {}

    def sign_in(self):
        attempt = own.Attempt(self.config, True, 'Also by itself.')
        self.openai.browser(attempt.url)
        self.test.assertEqual(attempt.wait(10), 'signed_in')
        chatgpt_plan.forget()

    def start(self):
        """The app, as after a start: everything it only had in memory is gone."""
        if self.app is not None:
            self.app.stop.set()  # as systemd stops it: the app and its engine at one moment
            self.app.own_loop().engine.close()
            self.kept.close()
            chatgpt_plan.forget()
        app = self.app = object.__new__(main.App)
        app.config, app.store = self.config, main.Store(self.config['database'])
        app.store.accounts = self.config['accounts']
        # As the service has it (machine/app/serve.py): a new connection reads the whole schema, and 25,000 of them were most of the time here
        self.kept = contextlib.ExitStack()
        self.kept.enter_context(app.store.keep_open())
        self.test.addCleanup(self.kept.close)
        app.status_helper, app.usage_limit, app.stop = True, None, threading.Event()
        app.batch_review_on = (lambda: False) if self.kind == 'review' else (lambda: True)
        app.quick_first_review = lambda db: 0
        app.store.first_magic_done = lambda db: True
        app.background_spaced = lambda *a, **k: True
        app.background_gap = lambda *a, **k: True
        app.briefing_waits = lambda *a, **k: False
        app.routine_spawn = lambda target, run_id: target(run_id)
        app.skills = SimpleNamespace(importer=self.__dict__.setdefault('importer', Importer()), mine=lambda: {})
        app.skills_read, app.skills_lease_release = lambda *a: {}, lambda *a: None
        if self.included:
            app.fallback_health().check = lambda config, model: True
            app.fallback_health().observed('included/gpt-6-luna', True)
            app.included_budget = lambda fresh=False: {'used': 1.0, 'drafts_used': 0.0, 'cap': 20.0, 'resets_at': time.time() + 9 * 86400, 'used_up': False}
        engine = host.Host([self.test.program])
        self.test.addCleanup(engine.close)
        with mock.patch.object(host, 'of', return_value=engine):
            app.own_loop()

    def mail(self, *bodies, sender='dana@globex.example', **meta):
        self.app.store.commit_page('work', {}, [
            {'account_id': 'work', 'source_id': f's{n}', 'kind': 'gmail.message', 'occurred_at': (timeutil.clock() - dt.timedelta(days=20 if self.kind == 'notes' else 0)).isoformat(),
             'title': f'Chairs {n}', 'body': body, 'deleted': False, 'metadata': {'from': sender, 'to': 'robin@acme.example', 'thread_id': f't{n}', **meta}}
            for n, body in enumerate(bodies)], **({'history': True} if self.kind == 'notes' else {}))

    def begin(self):
        app, mine = self.app, {'sender': 'robin@acme.example', 'labels': ['SENT']}
        if self.kind in ('todo', 'chat'):
            self.mail('Dana asks for fourteen chairs')
            self.sid = app.store.suggest('task:one', 'Answer Dana about the chairs', 'I can draft this.', [1])['id']
            app.store.decide(self.sid, 'accept', '', 'click-one', 'dashboard')
            if self.kind == 'chat':
                self.until(lambda: self.one('SELECT status FROM suggestions') == 'prepared' and self.idle())
                app.store.decide(self.sid, 'other', 'Half as many words, please', 'chat-two', 'dashboard')
        elif self.kind in ('review', 'batch'):
            self.mail('Dana asks for fourteen chairs')
        elif self.kind == 'notes':
            self.mail(RULE, **mine)
            with app.store.connect() as db:
                history_store.save(db, 'work', {}, timeutil.now(), 10, timeutil.now(), timeutil.now(), 365)
                db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES('first_import:work',?)", (timeutil.now(),))
        elif self.kind == 'profile':
            self.mail(*SENT, **mine, to='dana@globex.example')
            app.store.profile_start()
        elif self.kind == 'skills':
            app.skills_find_start('t1', [])
        elif self.kind == 'routine':
            app.action('routine_new', {'words': 'every day at 9, sum up my open deals'}, owner_dashboard=True)
            now = timeutil.clock(timeutil.local_tz())
            nine = now.replace(hour=9, minute=1, second=0) + dt.timedelta(days=now.hour >= 9)
            self.clock.jump((nine - now).total_seconds())
        self.asked = len(self.openai.asked)

    # --- what the model says, by what it was sent
    def said(self, body):
        text = json.dumps(body['input'], ensure_ascii=False)
        done = self.went(body['input'])
        if self.kind == 'batch' and not body.get('tools'):
            return [says(json.dumps({'todos': [{'event_ids': [1], 'title': 'Order the chairs', 'body': 'Dana needs fourteen.'}]}))]
        if self.kind == 'notes':
            if 'Below are older messages' in text:
                at = text.index('H', text.index('At most 20 items')) if 'At most 20 items' in text else 0
                key = text[at:].split(' ', 1)[0]
                return [says(json.dumps({'items': [{'kind': 'preference', 'text': 'You send contracts as PDF only.', 'quote': RULE, 'message': key, 'holds_for': 'everyone', 'because': RULE,
                                                    'is_about': 'owner', 'does_it': 'owner', 'area': 'work'}]}))]
            if 'Each note below was made' in text:
                return [says(json.dumps({'N1': {'private': 'no', 'right': True, 'worth': True}}))]
            return [says(json.dumps({'rules': [], 'ended': [], 'removed': []}))]
        if not body.get('tools'):
            return [says('{}')]
        n = sum(i['type'] == 'function_call' for i in body['input']) + 1
        if self.kind in ('todo', 'chat'):
            mine = [a for a in self.since_the_owner(body)]
            if 'events' not in mine:
                return [calls('events', n, event_ids=[1], account_ids=['work'])]
            if 'prepare' not in mine:
                short = 'Half as many words, please' in text
                return [calls('prepare', n, suggestion_id=self.sid, job_id=self.one('SELECT job_id FROM preparations'), body='The answer to Dana is ready.' + (' Shorter now.' if short else ''), outcome='needs_you', needs='check the draft and send it', **({'note_kind': 'style'} if short else {}),
                              next_action={'kind': 'email', 'account_id': 'work', 'to': ['dana@globex.example'], 'subject': 'Chairs',
                                           'body': 'Fourteen chairs it is.' if short else 'Hi Dana, you will get your fourteen chairs on Friday.'})]
            return [says('Saved.')]
        if self.kind in ('review', 'batch'):
            claim = next((json.loads(i['output']) for i in reversed(body['input']) if i['type'] == 'function_call_output' and 'analysis_id' in str(i['output'])), None)
            if not claim or 'begin_analysis' not in done:
                return [calls('begin_analysis', n, account_ids=['work'], limit=120)]
            if 'suggest' not in done:
                return [calls('suggest', n, dedupe_key='chairs', title='Order the chairs', body='Dana needs fourteen.', event_ids=[1])]
            return [calls('finish_analysis', n, analysis_id=claim['analysis_id'], summary='One to-do', reviewed_ids=[1])] if 'finish_analysis' not in done else [says('Done.')]
        if self.kind == 'profile':
            return [calls('profile_evidence', n, page=1)] if not done else [calls('save_profile', n, profile=DRAFT)] if 'save_profile' not in done else [says('NO_REPLY')]
        if self.kind == 'skills':
            return [calls('skills_found', n, recommended=[{'key': ITEM['key'], 'why': 'You send quotes for chairs.'}])] if not done else [says('NO_REPLY')]
        return [calls('events', n, query='deals', limit=5, account_ids=['work'])] if not done else [calls('routine_result', n, text='Two deals are open.', name='Open deals')]

    @staticmethod
    def went(items):
        """The actions that were answered with something else than an error."""
        said = {i['call_id']: str(i['output']) for i in items if i['type'] == 'function_call_output'}
        return [json.loads(i['arguments'])['action'] for i in items
                if i['type'] == 'function_call' and i['name'] == 'assistant_signals' and not said.get(i['call_id'], '{"error"').startswith(('{"error"', '{"note": "Interrupted'))]

    def since_the_owner(self, body):
        at = max((n for n, i in enumerate(body['input']) if i['type'] == 'message' and i['role'] == 'user' and 'Half as many words, please' in json.dumps(i)), default=-1)
        return self.went(body['input'][at + 1:])

    # --- the app's own steps
    def step(self):
        self.clock.tick()
        app = self.app
        if check := app.model_check_kick():  # the AI's own check, as the review worker has it made
            check.join(self.LONG + 5)
        if self.kind in ('todo', 'chat'):
            app.preparation_step()
        elif self.kind in ('review', 'batch'):
            app.review_step()
        elif self.kind == 'notes':
            app.history_notes_step({'model': background_model})
        elif self.kind in ('profile', 'skills'):
            app.profile_step()
        else:
            app.routines_step()
        if self.included:
            app.check_fallback()

    def idle(self):
        """No run of the engine and no thread of the notes is at work."""
        loop, thread = self.app.own_loop(), getattr(self.app, 'history_notes_thread', None)
        if self.kind == 'notes' and thread and thread.is_alive():  # a pass that waits is begun again at each look
            asked = len(self.openai.asked)
            thread.join(self.LONG)
            return len(self.openai.asked) == asked
        return all(run.done is not None for run in list(loop.runs.values()))

    def settle(self, seconds=20):
        """Steps until nothing moves any more at this moment."""
        end, still = REAL_MONOTONIC() + seconds, 0
        while still < 4:
            before = self.state()
            self.step()
            still = still + 1 if self.idle() and self.state() == before else 0
            if REAL_MONOTONIC() > end:
                raise AssertionError(f'never still: {self.state()}')
            time.sleep(0.01)

    def until(self, done, seconds=20):
        end = REAL_MONOTONIC() + seconds
        while not done():
            if REAL_MONOTONIC() > end:
                raise AssertionError(f'it never came: {self.state()}')
            self.step()
            time.sleep(0.01)

    def rows(self, query):
        with self.app.store.connect() as db:
            return [tuple(row) for row in db.execute(query)]

    def one(self, query):
        return (self.rows(query) or [(None,)])[0][0]

    def state(self):
        """What is kept of this work, and the calls so far."""
        table = {'todo': 'SELECT status,error,retry_at FROM preparations', 'review': 'SELECT status,error FROM review_runs', 'notes': 'SELECT count(*) FROM facts',
                 'profile': 'SELECT status,error,attempts FROM profile_runs', 'routine': 'SELECT state,error,retry_at,result FROM routine_runs'}
        return self.rows(table[{'chat': 'todo', 'batch': 'review', 'skills': 'profile'}.get(self.kind, self.kind)]), len(self.openai.asked), len(self.azure.asked)

    def finished(self):
        """How often this work's result is there."""
        if self.kind in ('todo', 'chat'):
            wanted = 'Fourteen chairs it is.' if self.kind == 'chat' else 'Hi Dana, you will get your fourteen chairs on Friday.'
            return sum(status == 'prepared' and wanted in (action or '') for status, action in self.rows('SELECT status,next_action FROM suggestions')) if self.idle() else 0
        if self.kind in ('review', 'batch'):
            return self.one('SELECT count(*) FROM suggestions') if not self.one('SELECT count(*) FROM events WHERE analyzed_version<version') else 0
        if self.kind == 'notes':
            return self.one("SELECT count(*) FROM facts WHERE text LIKE '%contracts as PDF%'")
        if self.kind == 'profile':
            return self.one("SELECT count(*) FROM profile_runs WHERE status='ok' AND draft IS NOT NULL")
        if self.kind == 'skills':
            return sum(1 for _, picks in self.importer.reports if picks)
        return self.one("SELECT count(*) FROM routine_runs WHERE result='Two deals are open.'")

    def sent(self):
        return self.one('SELECT count(*) FROM action_jobs')

    def wait_for_it(self, hours, step):
        """Time goes by, `step` seconds at a time: the seconds until the work is finished, or None."""
        began = self.clock.ahead
        while self.clock.ahead - began <= hours * 3600:
            self.settle()
            if self.finished():
                return round(self.clock.ahead - began)
            self.clock.jump(step)
        return None

    def seen(self):
        """What the owner's page gets to show."""
        pause = self.app.model_pause()
        return {'pause': pause and {k: (round(v - time.time()) if k == 'until' and v else v) for k, v in pause.items()}, 'state': self.state()[0]}


class Works(unittest.TestCase):
    BENCH = Bench

    @classmethod
    def setUpClass(cls):
        cls.program = engine_program.built()
        if not cls.program:
            raise unittest.SkipTest('no Rust here')

    @contextlib.contextmanager
    def bench(self, kind, **more):
        inner = unittest.TestCase()
        inner.program = self.program
        try:
            yield self.BENCH(inner, kind, **more)
        finally:
            inner.doCleanups()

    def test_with_nothing_wrong(self):
        for kind in KINDS:
            with self.subTest(kind=kind), self.bench(kind) as bench:
                self.assertLessEqual(bench.wait_for_it(1, 60) or 0, 60, bench.state())
                self.assertEqual((bench.finished(), bench.sent(), len(bench.azure.asked)), (1, 0, 0))


FAULTS = ('limit 5h', 'limit week', 'ended', 'renew', 'renew 503', 'renew 400', 'restart', 'model gone', 'model unlisted', 'down', 'limit before', 'ended before', 'signin away')


SOME = ('limit 5h', 'restart')  # what the usual run does here, the sign-ins that end in test_plan_failures_signin.py and _signed_out.py; FAULTS=all does every one


class Failures(Works):
    test_with_nothing_wrong, ALL, NAMED, SOME = None, FAULTS, False, SOME  # NAMED: the provider says when a limit is over

    @staticmethod
    def of_the_work(asked):
        return [body for body in asked if PROMPT not in json.dumps(body['input'])]  # the AI's own check looks now and then whether it is over sooner

    def fault(self, bench, fault, hit, first, hours):
        """Makes it go wrong from here on. `hit(n)`: whether the n-th question is one of those."""
        openai, at = bench.openai, self.at
        if fault == 'signin away':  # OpenAI gives no new tokens until three hours into the work
            self.began = None
            openai.fail[TOKENS] = lambda form: (503, {}) if self.began is None or bench.clock.ahead < self.began + 3 * 3600 else None
            bench.clock.jump(3500)
        elif fault.startswith('limit'):
            openai.wrong = lambda n: LIMIT if hit(n) else None
            if fault == 'limit before':
                self.assertRaises(Exception, chatgpt_plan.run, bench.config, 'hi', purpose='history_notes')
        elif fault == 'ended before':
            openai.live.clear()
            self.assertRaises(own.Refused, own.access, bench.config, True, refused=own.access(bench.config, True)[0])
        elif fault == 'ended':
            openai.wrong = lambda n: (openai.live.clear(), 'token')[1] if n - first == at else None
        elif fault == 'renew':
            openai.wrong = lambda n: 'token' if n - first == at else None
        elif fault.startswith('renew '):
            openai.wrong = lambda n: 'token' if n - first == at else None
            bad = [(503, {}) if fault == 'renew 503' else (400, {'error': 'something_else'})]
            openai.fail[TOKENS] = lambda form: bad.pop() if bad else None
        elif fault == 'model gone':
            openai.wrong = lambda n: (404, {'error': {'code': 'model_not_found', 'message': 'The model gpt-6.2-sol does not exist'}}) if openai.asked[n - 1]['model'] == 'gpt-6.2-sol' else None
        elif fault == 'down':  # for three hours
            self.began = None
            openai.wrong = lambda n: (503, {'error': {'code': 'server_is_overloaded', 'message': 'The server is overloaded'}}) if hit(n) and (self.began is None or bench.clock.ahead < self.began + 3 * 3600) else None
        elif fault == 'model unlisted':
            openai.models = [m for m in openai.models if m['slug'] != 'gpt-6.2-sol']
            chatgpt_plan.forget()
            openai.wrong = lambda n: (404, {'error': {'code': 'model_not_found'}}) if openai.asked[n - 1]['model'] == 'gpt-6.2-sol' else None

    def one(self, kind, fault, at, included):
        before = fault.endswith(' before') or fault == 'signin away'  # wrong before the work begins
        with self.bench(kind, included=included, begin=not before) as bench:
            openai, first, state, self.at = bench.openai, len(bench.openai.asked), {'on': True}, at
            hours = 5 if fault == 'limit 5h' else 7 * 24 if fault.startswith('limit') else 6
            step = 300 if hours == 6 else 600 if included and kind != 'notes' or hours == 5 else 4 * 3600  # a week in 42 looks
            if fault == 'restart':
                openai.slow = 0.3
                bench.until(lambda: len(openai.asked) - first >= at)
                openai.slow = 0
                bench.start()
            else:
                self.fault(bench, fault, lambda n: state['on'] and n - first >= at, first, hours)
                if before:
                    bench.begin()
            self.began = bench.clock.ahead
            bench.settle()
            seen, view, holds = bench.seen(), None, []
            try:
                view = bench.app.chatgpt_own_view()
                view = view and {k: v for k, v in view.items() if v and k in ('problem', 'move', 'dead', 'waiting', 'ended', 'signed_in')}
            except Exception as error:
                view = repr(error)
            took = 0 if bench.finished() else bench.wait_for_it(hours, step)
            asked_for = kind in ('todo', 'chat')
            if took is None:
                holds = [h for h in (getattr(bench.app.store, 'preparation_holds', None) or {}).values()]
                state['on'] = False
                if fault.startswith('ended'):
                    bench.sign_in()
                took = bench.wait_for_it(6, step)
                took = took if took is None else ('then', took)
            bench.settle()
            done, sent, calls, azure, rows = bench.finished(), bench.sent(), len(self.of_the_work(openai.asked[first:])), len(bench.azure.asked), len(bench.state()[0])
            said = f'{kind:8}{fault:15}at={at} incl={int(included)} done={took} times={done} sent={sent} calls={calls} azure={azure} holds={holds} seen={seen} own={view} end={str(bench.state()[0][-1:])[:120]} rows={rows}'
            print(said, flush=True)
            wrong = []
            if took is None or isinstance(took, tuple) and took[1] > max(step, 3600):
                wrong.append('it never went on')
            if done != 1 or sent:
                wrong.append('not once, or something was sent')
            if kind in ('review', 'batch') and rows > 2:
                wrong.append('more than one failed review kept')
            if kind in ('todo', 'chat') and not included and openai.asked and sum(i['type'] == 'message' and i['role'] == 'user' for i in openai.asked[-1]['input']) > 3:
                wrong.append('each try stayed in what the model reads')
            if calls > (30 * hours if fault == 'down' else 12 + 4 * hours):  # in an outage what they wait for asks more often, and each of those is more questions
                wrong.append('it asked again and again')
            if included and kind != 'notes' and (not azure or isinstance(took, tuple) or took > 1200):
                wrong.append('Included AI did not take over')
            if holds and asked_for and {'why': holds[0]['why'], 'until': bool(holds[0]['until'])} != {'why': 'signin' if fault.startswith('ended') else 'limit', 'until': self.NAMED and fault.startswith('limit')}:
                wrong.append('its to-do says something else')
            if isinstance(took, tuple) and asked_for and not holds:
                wrong.append('its to-do says nothing')
            return wrong

    def test_every_failure(self):
        asked = os.environ.get('FAULTS')
        for fault in self.ALL if asked == 'all' else asked.split(',') if asked else self.SOME:
            for kind in KINDS if asked else (k for k in KINDS if k in ('todo', 'batch', 'profile', 'routine')):
                if kind == 'chat' and (' before' in fault or fault == 'signin away'):
                    continue  # it is said on a draft, and there is none yet
                for at in (1,) if kind in ('batch', 'notes') or 'before' in fault or not asked else (1, 2):
                    for included in (False, True) if fault.startswith(('limit', 'ended')) else (False,):
                        for turn in range(REPEAT):
                            with self.subTest(kind=kind, fault=fault, at=at, included=included, turn=turn):
                                self.assertEqual(self.one(kind, fault, at, included), [])


if __name__ == '__main__':
    unittest.main()
