"""The first look: on a new install with reviews off, one preview of the last week starts by itself once a model and a
source are there and the first import settled. Read-only like any preview; never twice, never after the owner's own
preview or after reviews were on. Also what the dashboard shows while reviews run, and when the graph picks up new
signals and organization profiles. No Gateway, no Telegram: the runner is a fake and nothing is sent."""
import datetime as dt, importlib.util, json, sqlite3, subprocess, tempfile, unittest
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch

import models
from machine.app import first_look
from machine.setup import open_setup
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('first_look_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
HAS_MODEL = models.has_model  # the real one: each test patches it everywhere


def model_patch(name, value):
    # a model helper as this test's assistant.py, models.py's own functions and every other module that imports its
    # name (machine/app/status.py's needs_you) all see it
    stack = ExitStack()
    stack.enter_context(patch_everywhere(a, name, return_value=value))
    return stack


class Runner:
    def __init__(self, *results): self.results = list(results); self.requests = []
    def __call__(self, request): self.requests.append(request); return {'status': self.results.pop(0)}


def signal(source_id, account='work', days_ago=1, kind='gmail.message'):
    when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days_ago)).isoformat()
    return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': when, 'title': 'Pricing question',
            'body': 'Can you confirm?', 'metadata': {'from': 'Sam Example <sam@example.com>'}, 'deleted': False}


class FirstLook(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.batch_review_on = lambda: False  # the agent turn (batched runs: test_review_batch_calls.py)
        self.app.config = {'accounts': [{'id': 'gateway', 'service': 'gateway'}, {'id': 'work', 'service': 'gmail'}],
                           'review_worker': {'enabled': False}, 'delivery_enabled': False}
        model = patch_everywhere(a, 'has_model', return_value=True); model.start(); self.addCleanup(model.stop)

    def later(self, minutes):
        return patch_everywhere(a, 'now', return_value=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=minutes)).isoformat(timespec='seconds'))

    def state(self, minutes=0):
        with self.later(minutes), self.store.connect() as db:
            return self.app.first_look(db)

    def test_a_mailbox_with_nothing_from_the_week_says_so_once_it_is_read(self):
        self.app.config['review_worker']['enabled'] = True
        self.assertEqual(self.state(10)['why'], 'sources')  # nothing read yet
        self.store.commit_page('work', {'mode': 'bootstrap'}, [])
        self.assertEqual(self.state(10)['why'], 'mail')
        self.store.commit_page('work', {'mode': 'incremental', 'backfilled_at': a.now()}, [])
        self.assertEqual(self.state(10)['why'], 'mail')  # the month before it comes first (test_look_back_now.py)
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('look_back',?,'{\"ids\":[]}')", (a.now(),))
        self.assertEqual(self.state(10)['why'], 'quiet')
        self.store.commit_page('work', {'mode': 'incremental', 'backfilled_at': a.now()}, [signal('m1')])
        self.assertEqual(self.state(10)['state'], 'due')  # the first new one gets its first look

    def runs(self):
        with self.store.connect() as db: return [dict(r) for r in db.execute('SELECT * FROM review_runs ORDER BY started_at')]

    def test_it_waits_for_a_model_a_source_and_the_first_import_then_starts_one_bounded_preview(self):
        self.store.commit_page('gateway', {}, [signal('log', 'gateway', kind='gateway.log')])
        self.assertEqual(self.state(10)['why'], 'sources')  # The Machine's own log is not a source
        with patch_everywhere(a, 'has_model', return_value=False):
            self.assertEqual(self.state(10)['why'], 'model')
        self.store.commit_page('work', {}, [signal(f'm{n}', days_ago=3) for n in range(30)] + [signal('old', days_ago=20)])
        # The quick look takes the week's most promising at once, whatever their age within the week
        self.assertEqual(self.state(), {'state': 'due', 'quick': True, 'waiting': a.QUICK_LOOK_SIGNALS, 'total': 30, 'batch': a.QUICK_LOOK_SIGNALS, 'hours': 168, 'days': 7, 'unit': 'email'})
        runner = Runner('admitted')
        with self.later(4):
            self.assertEqual(self.app.review_step(runner), 'admitted')
        run = self.runs()[0]
        self.assertEqual((run['preview'], run['auto'], run['planned']), (1, 1, a.QUICK_LOOK_SIGNALS))  # bounded, never the 20-day-old one
        self.assertEqual(runner.requests[0]['action'], 'start')
        self.assertEqual(self.app.config['review_worker'], {'enabled': False})  # reviews stay off: that is the owner's choice
        self.assertIsNone(self.state(5))  # running: nothing new
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok',finished_at=?", (a.now(),))
            db.execute("UPDATE events SET analyzed_version=version WHERE occurred_at>=?", ((dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=7)).isoformat(),))
        self.assertIsNone(self.state(60))  # the week looked through: done
        self.assertIsNone(self.app.review_step(Runner()))

    def test_the_dashboard_s_live_view_never_waits_on_models_status(self):
        # A new owner's AI sign-in on a busy Machine: one `openclaw models status` took 20 s and more, and the dashboard,
        # which asks for the live view every 5 s while it waits for the AI, said the Machine was slow to answer
        calls = []
        with patch_everywhere(a, 'has_model', side_effect=lambda config=None, wait=True, answered=None, unknown=True: calls.append(wait) or False):
            self.assertEqual(self.app.review_live()['first_look']['why'], 'model')
            self.assertEqual(calls, [False])
            self.assertEqual(self.state(10)['why'], 'model')  # the review worker's own round still reads it
            self.assertEqual(calls, [False, True])
        import threading
        import time
        reads, go = [], threading.Event()
        self.addCleanup(go.set)
        slow = patch.object(models, '_read_model_ready', side_effect=lambda *args: reads.append(1) or go.wait(20) and False)
        with slow, patch_everywhere(a, 'main_model', return_value='claude-cli/claude-opus-5-5'), \
                patch_everywhere(a, 'has_model', side_effect=HAS_MODEL):
            models._model_ready.clear()
            self.addCleanup(models._model_ready.clear)
            started = time.monotonic()
            self.assertEqual(self.app.review_live()['first_look']['why'], 'model')  # not read yet: still connecting
            self.assertLess(time.monotonic() - started, 10)  # the reading takes 20 s
            for _ in range(400):  # read meanwhile, beside the request
                if reads:
                    break
                time.sleep(0.05)
            self.assertEqual(reads, [1])
            models._model_ready['claude-cli/claude-opus-5-5'] = (time.monotonic() + 600, True)  # read: it can run
            self.assertEqual(self.app.review_live()['first_look']['why'], 'model_check')

    def test_a_review_prompt_over_the_runner_limit_ends_the_run_visibly_instead_of_retrying_as_unavailable(self):
        self.store.commit_page('work', {}, [signal(f'm{n}', days_ago=3) for n in range(30)])
        runner = Runner('admitted')
        with self.later(4), patch_everywhere(a, 'PROMPT_LIMIT', 100), self.assertLogs(a.LOG, 'ERROR'):
            self.assertEqual(self.app.review_step(runner), 'error')
        self.assertEqual(runner.requests, [])  # never sent: the runner would refuse it every time
        run, = self.runs()
        self.assertEqual((run['error'], run['last_error']), ('prompt_too_long', 'prompt_too_long'))
        self.assertTrue(run['finished_at'])

    def test_the_runner_and_the_service_agree_on_the_prompt_limit(self):
        runner = open(a.ROOT / 'helpers' / 'preparation-run.mjs').read()
        self.assertIn(f'Array.from(request.message).length>{a.PROMPT_LIMIT})', runner)

    def test_a_failed_first_look_keeps_coming_back_at_most_five_minutes_apart(self):
        self.store.commit_page('work', {}, [signal('m1', days_ago=3)])
        for attempt in range(a.FIRST_LOOK_TRIES):
            with self.later(5 + attempt * 40):
                self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
            with self.later(5 + attempt * 40), self.store.connect() as db:
                db.execute("UPDATE review_runs SET status='error',finished_at=? WHERE finished_at IS NULL", (a.now(),))
            self.assertEqual(self.state(6 + attempt * 40)['why'], 'retry')
        # Never given up on (2026-10-27: a first look that failed three times never came back): every five minutes at
        # most, since a new owner waits for their first to-do
        self.assertEqual(self.state(5 + 2 * 40 + 4)['why'], 'retry')  # 2, 4, then 5 minutes after a failure
        self.assertEqual(self.state(5 + 2 * 40 + 6)['state'], 'due')
        self.assertEqual(self.state(500)['state'], 'due')

    def test_a_first_look_a_gateway_restart_cut_off_is_not_a_try(self):
        self.store.commit_page('work', {}, [signal('m1', days_ago=3)])
        for attempt in range(2 * a.FIRST_LOOK_TRIES):
            with self.later(5 + attempt * 40):
                self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
            with self.later(5 + attempt * 40), self.store.connect() as db:
                db.execute("UPDATE review_runs SET status=?,finished_at=? WHERE finished_at IS NULL", ('aborted' if attempt < 4 else 'error', a.now()))
            self.assertEqual(self.state(6 + attempt * 40)['why'], 'retry')
        self.assertEqual(self.state(500)['state'], 'due')  # and still not given up on

    def test_it_waits_while_setup_in_a_terminal_still_asks_and_a_no_there_counts(self):
        self.store.commit_page('work', {}, [signal('m1')])
        app = self.store.path.parent
        subprocess.run(['git', 'init', '-q', str(app)], check=True)
        with patch.object(first_look, 'ROOT', app):
            with open_setup.held(app):
                self.assertIsNone(self.state(10))
            self.assertEqual(self.state(10)['state'], 'due')
        path, restarted = app / 'config.json', []
        path.write_text(json.dumps(self.app.config))
        open_setup.no_first_look(path, lambda: restarted.append(json.loads(path.read_text())))
        self.app.config = restarted[0]
        self.assertIsNone(self.state(10))

    def test_never_after_the_owners_own_preview_after_reviews_were_on_or_when_turned_off(self):
        self.store.commit_page('work', {}, [signal('m1')])
        self.app.config['review_worker']['first_look'] = False
        self.assertIsNone(self.state(10))
        self.app.config['review_worker'] = {'enabled': False}
        self.app.start_preview()
        self.assertIsNone(self.state(10))
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET preview=0,status='ok',finished_at=?", (a.now(),))
        self.assertIsNone(self.state(10))
        self.app.config['review_worker'] = {'enabled': True}
        self.assertIsNone(self.state(10))

    def test_the_live_view_shows_progress_steps_and_the_next_review(self):
        self.store.commit_page('work', {}, [signal(f'm{n}') for n in range(5)] + [signal('c1', kind='calendar.event')])
        with self.later(5):
            self.app.review_step(Runner('admitted'))
        run_id = self.runs()[0]['run_id']
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
            items = [{'id': i, 'version': 1, 'page': 0} for i in ids]
            db.execute("INSERT INTO analyses(id,started_at,items,status,owner_session,owner_run) VALUES('a1',?,?,'complete',?,?)",
                       (a.now(), json.dumps(items[:4]), a.REVIEW_SESSION_PREFIX + run_id, run_id))
            db.execute("INSERT INTO analyses(id,started_at,items,status,owner_session,owner_run) VALUES('a2',?,?,'running',?,?)",
                       (a.now(), json.dumps(items[4:]), a.REVIEW_SESSION_PREFIX + run_id, run_id))
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('org:globex.example','org','Globex',1,1,'{}')")
        transcript = Path(self.temp.name) / 'agent.sqlite'
        self.app.config['agent_db'] = str(transcript)
        with sqlite3.connect(transcript) as db:
            db.execute('CREATE TABLE session_windows(session_key TEXT,session_id TEXT,created_at INTEGER)')
            db.execute('CREATE TABLE transcript_events(session_id TEXT,seq INTEGER,created_at INTEGER,event_json TEXT,event_zstd BLOB)')
            db.execute('INSERT INTO session_windows VALUES(?,?,1)', (a.REVIEW_SESSION_PREFIX + run_id, 's1'))
            base = int(dt.datetime.now(dt.timezone.utc).timestamp() * 1000) + 60_000
            calls = [{'action': 'graph', 'args': {'node_id': 'org:globex.example'}},
                     {'action': 'events', 'args': {'query': 'the secret words of a message'}},
                     {'action': 'suggest', 'args': {'title': '**Reply** to Globex', 'body': 'Never shown'}}]
            for n, call in enumerate(calls):
                event = {'message': {'role': 'assistant', 'content': [{'type': 'toolCall', 'name': 'assistant_signals', 'arguments': call}]}}
                db.execute('INSERT INTO transcript_events VALUES(?,?,?,?,NULL)', ('s1', n, base + n * 1000, json.dumps(event)))
        live = self.app.review_live()
        run = live['runs'][0]
        self.assertEqual((run['done_count'], run['planned'], run['claimed_count'], run['account_ids']), (4, 6, 6, ['work']))
        titles = [s['title'] for s in run['steps']]
        self.assertEqual(titles[:3], ['Suggesting: Reply to Globex', 'Looking through earlier messages', 'Looking up Globex'])
        self.assertIn('Reading 4 emails', titles)
        self.assertIn('Reading 1 email, 1 meeting', titles)
        self.assertNotIn('secret', json.dumps(run['steps']))
        self.assertNotIn('Never shown', json.dumps(run['steps']))
        self.assertIsNone(live['queue'])  # reviews off: no regular review waits
        status = self.store.snapshot([{'id': 'work', 'boundary': 'work:Acme'}])
        self.assertEqual(status['review_runs'][0]['done_count'], 4)

    def test_queue_says_how_many_wait_and_when_the_next_review_starts(self):
        self.app.config['review_worker'] = {'enabled': True, 'min_signals': 40, 'max_wait_minutes': 15, 'gap_seconds': 600}
        self.store.commit_page('work', {}, [signal('m1'), signal('m2')])
        with self.store.connect() as db:
            queue = self.app.review_queue(db)
        self.assertEqual((queue['waiting'], queue['why']), (2, 'batch'))
        start = dt.datetime.fromisoformat(queue['starts_at']) - dt.datetime.now(dt.timezone.utc)
        self.assertTrue(dt.timedelta(minutes=13) < start <= dt.timedelta(minutes=16))

    def test_on_day_one_a_full_review_waits_three_minutes_after_the_last_one_also_with_a_to_do(self):
        import sqlite3
        import machine.app.first_look as looks
        current = dt.datetime.now(dt.timezone.utc)
        ago = lambda **kw: (current - dt.timedelta(**kw)).isoformat()  # noqa: E731
        settings = {'max_wait_minutes': 15, 'gap_seconds': 600}

        def gap(waiting, todo=True, started=ago(hours=1), runs=0):
            db = sqlite3.connect(':memory:')
            self.addCleanup(db.close)
            db.executescript('CREATE TABLE milestones(name,at); CREATE TABLE suggestions(id); CREATE TABLE review_runs(started_at);'
                             'CREATE TABLE events(analyzed_version,version,deferrals)')
            db.executemany('INSERT INTO milestones VALUES(?,?)', [('tracking_since', started), ('first_dig_done', ago(minutes=50))])
            db.executemany('INSERT INTO suggestions VALUES(?)', [('s1',)] * todo)
            db.executemany('INSERT INTO review_runs VALUES(?)', [(ago(minutes=5),)] * runs)
            db.executemany('INSERT INTO events VALUES(0,1,0)', [()] * waiting)
            out = looks.first_day_waits(db, settings, current)
            return out['gap_seconds'], out['max_wait_minutes']

        full = looks.RUN_SIGNAL_BUDGET
        self.assertEqual(gap(full), (180, 15))
        self.assertEqual(gap(full - 1), (600, 15))  # little waits: the usual pause
        self.assertEqual(gap(1, todo=False), (180, 3))  # no to-do yet: all of the shorter waits
        self.assertEqual(gap(full, runs=looks.FIRST_DAY_REVIEWS), (600, 15))
        self.assertEqual(gap(full, started=ago(days=3)), (600, 15))

    def test_new_profiles_wait_for_the_timed_rebuild_and_a_first_import_does_not(self):
        before = self.app.graph_freshness()
        self.store.commit_page('work', {}, [signal('m1')])
        self.assertNotEqual(self.app.graph_freshness(), before)  # no organizations yet (the first import): within a minute
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('org:initech.example','org','Initech',1,1,'{}')")
        before = self.app.graph_freshness()
        with self.store.connect() as db:
            a.enrichment.save(db, 'globex.example', 'found', {'name': 'Globex', 'industry': 'Software'}, a.now())
        self.store.commit_page('work', {}, [signal('m2')])
        self.assertEqual(self.app.graph_freshness(), before)  # a profile, a message: the next timed rebuild (GRAPH_EVERY_SECONDS)


class MainModelMustRun(unittest.TestCase):
    """A main model set in the config is not enough: its provider needs a sign-in or key (`openclaw models status`,
    no model call), else the first look waits and the dashboard says so. A fallback without one doesn't block."""
    def setUp(self):
        models._model_ready.clear(); self.addCleanup(models._model_ready.clear)

    def status(self, missing, fallbacks=()):
        out = json.dumps({'resolvedDefault': 'openai/gpt-6-astra', 'fallbacks': list(fallbacks), 'auth': {'missingProvidersInUse': missing}})
        calls = []
        return calls, lambda args, **kw: calls.append(args) or type('R', (), {'stdout': out, 'returncode': 0})()

    def test_an_unsigned_main_model_is_no_model(self):
        with model_patch('main_model', 'openai/gpt-6-astra'):
            calls, run = self.status(['openai'])
            self.assertFalse(a.model_ready({'openclaw': '/x/openclaw'}, run))
            self.assertEqual(calls, [['/x/openclaw', 'models', 'status', '--json']])
            self.assertFalse(a.model_ready({}, run))  # cached: no second node process
            self.assertEqual(len(calls), 1)
            with model_patch('model_ready', False):
                self.assertFalse(a.has_model())
                item = a.needs_you({'accounts': [], 'manage_url': 'https://cp.example/setup'})[0]
            self.assertEqual((item['id'], item['url'], item['action']), ('model-signed-out', 'https://cp.example/setup?step=model#model', 'Fix it'))
            self.assertEqual(item['text'], 'ChatGPT isn’t connected. Nothing gets checked until you connect it or choose another AI.')
        for model, name in (('claude-cli/claude-sonnet-5-5', 'Claude'), ('mistral/mistral-medium-latest', 'Mistral'), ('local/some-model', 'Your AI')):
            with model_patch('main_model', model), model_patch('model_ready', False):
                self.assertTrue(a.needs_you({'accounts': []})[0]['text'].startswith(name + ' isn’t connected.'), model)

    def test_a_signed_in_main_model_or_an_unsigned_fallback_is_fine_and_unknown_does_not_block(self):
        with model_patch('main_model', 'claude-cli/claude-sonnet-5-5'):
            self.assertTrue(a.model_ready({}, self.status([])[1]))
            models._model_ready.clear()
            self.assertTrue(a.model_ready({}, self.status(['openai'], ['openai/gpt-6-astra'])[1]))
            models._model_ready.clear()
            self.assertIsNone(a.model_ready({}, lambda *x, **k: (_ for _ in ()).throw(OSError('no openclaw'))))
            models._model_ready.clear()
            with model_patch('model_ready', None):
                self.assertTrue(a.has_model())
                self.assertEqual(a.needs_you({'accounts': []}), [])
        with model_patch('main_model', ''):
            self.assertFalse(a.has_model())


if __name__ == '__main__':
    unittest.main()


class HostedReviewsStartByThemselves(unittest.TestCase):
    """A new hosted Machine's reviews turn on by themselves (the control plane, once its AI and mail are connected): its
    dashboard shows how far setup is, never "Reviews are off" with a Turn on button (tests/test_reviews_start_by_themselves_dashboard.mjs)."""
    def test_a_new_hosted_signup_and_not_the_others(self):
        hosted = {'manage_url': 'https://control.example/setup', 'started_at': '2026-11-03', 'review_worker': {'enabled': False}}
        self.assertTrue(a.reviews_start_by_themselves(hosted))
        self.assertFalse(a.reviews_start_by_themselves({**hosted, 'review_worker': {'enabled': True}}))  # on already
        self.assertFalse(a.reviews_start_by_themselves({**hosted, 'review_worker': {'enabled': False, 'first_look': False}}))  # turned off by the owner
        self.assertFalse(a.reviews_start_by_themselves({**hosted, 'started_at': '2026-10-01'}))  # set up before: the owner turns them on
        self.assertFalse(a.reviews_start_by_themselves({**hosted, 'manage_url': None}))  # self-hosted: ./install.sh --activate


class AiConnectingTest(unittest.TestCase):
    """A hosted Machine's AI sign-in going on: the hosting layer's note (no text, so it is no Needs you line) makes the
    dashboard say "Connecting ChatGPT…" instead of "Pick your AI", for as long as a sign-in can take."""
    def test_note(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'needs-you.json'
            config = {'needs_you_file': str(path), 'accounts': []}
            current = dt.datetime(2026, 11, 4, 16, 28, tzinfo=dt.timezone.utc)
            ago = lambda minutes: (current - dt.timedelta(minutes=minutes)).isoformat()
            write = lambda *notes: path.write_text(json.dumps(list(notes)))
            self.assertIsNone(a.ai_connecting(config, current))  # no file
            write({'id': 'ai-connecting', 'ai_connecting': 'ChatGPT', 'since': ago(1)})
            self.assertEqual(a.ai_connecting(config, current), {'name': 'ChatGPT', 'since': ago(1)})
            self.assertEqual(a.needs_you(config), [])  # not a line under Needs you
            write({'id': 'ai-connecting', 'ai_connecting': 'ChatGPT', 'since': ago(10), 'done': ago(2)})
            self.assertEqual(a.ai_connecting(config, current)['name'], 'ChatGPT')  # done: the model is still being set
            write({'id': 'ai-connecting', 'ai_connecting': 'ChatGPT', 'since': ago(10), 'done': ago(6)})
            self.assertIsNone(a.ai_connecting(config, current))  # done a while ago: "Pick your AI" is real again
            write({'id': 'ai-connecting', 'ai_connecting': 'Claude', 'since': ago(17)})
            self.assertIsNone(a.ai_connecting(config, current))  # longer than a sign-in can take
            for bad in ({'ai_connecting': '<b>x</b>', 'since': ago(1)}, {'ai_connecting': 'Claude', 'since': 'soon'},
                        {'ai_connecting': 'Claude', 'since': ago(1)[:19]}, {'ai_connecting': 7, 'since': ago(1)}, 'Claude'):
                write(bad)
                self.assertIsNone(a.ai_connecting(config, current), bad)
            path.write_text('{')
            self.assertIsNone(a.ai_connecting(config, current))
            self.assertIsNone(a.ai_connecting({}, current))
