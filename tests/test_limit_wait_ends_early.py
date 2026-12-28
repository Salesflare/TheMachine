"""To-dos that stopped at a usage limit wait for its reset, which can be weeks away. They go on earlier once new work may go
again: another AI took over, the main model is another one, the limit was raised, or the app started again."""
import datetime as dt
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import machine.main as machine_main  # noqa: E402
from machine.models import budget as model_budget  # noqa: E402
import model_fallback  # noqa: E402
from machine.runs import preparation_state  # noqa: E402
import timeutil  # noqa: E402

DAY = 86400
THEIRS = 'openai/gpt-6.1-sol'


class Waits(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.asked, self.full, self.works = [], True, False  # the starts, whether each ends on the limit, whether the fallback works
        self.model(THEIRS)
        self.app = self.start()

    def model(self, primary, *fallbacks):
        (self.folder / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': {'primary': primary, 'fallbacks': list(fallbacks)}}}}))

    def start(self, **config):
        """The app as it is after a start: it knows of no limit."""
        app = object.__new__(machine_main.App)
        app.config = {'accounts': [], 'database': str(self.folder / 'events.sqlite'), 'openclaw_config': str(self.folder / 'openclaw.json'), **config}
        app.store = machine_main.Store(app.config['database'])
        app.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(), 'title': 'Evidence',
                                            'body': 'Made-up evidence', 'metadata': {}, 'deleted': False}])
        app.usage_limit = None
        app._fallback_health = model_fallback.Health(lambda config, model: self.works)
        return app

    def openclaw(self, request):
        """A made-up OpenClaw: a start goes, and while the AI is at its limit the run ends on it."""
        if request['action'] == 'start':
            self.asked.append(request['job_id'])
            return {'status': 'admitted'}
        if not self.full:
            return {'status': 'pending'}
        receipt = {'status': 'error', 'error': 'usage_limited', 'retry_at': int(time.time()) + self.reset}
        self.app.note_usage_limit(receipt)
        return receipt

    reset = 5 * DAY

    def to_dos(self, count):
        for n in range(count):
            sid = self.app.store.suggest(f'task:{n}', f'Prepare draft {n}', 'I can draft this.', [1])['id']
            self.app.store.decide(sid, 'accept', '', f'click-{n}', 'dashboard')

    def step(self, times=1):
        for _ in range(times):
            self.app.preparation_step(self.openclaw)

    def rows(self):
        with self.app.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM preparations ORDER BY created_at')]

    def stopped(self, count=1):
        """`count` to-dos that all stopped at the limit."""
        self.to_dos(count)
        self.step()
        while any(r['error'] != 'usage_limited' for r in self.rows()):
            self.app.usage_limit = None
            self.step()
        self.asked.clear()
        self.step(3)
        self.assertEqual(self.asked, [])  # nothing changed: they wait
        self.assertEqual({r['status'] for r in self.rows()}, {'queued'})

    def goes_on(self):
        self.full = False
        self.step()
        self.assertEqual(len(self.asked), 1)
        self.assertEqual(self.rows()[0]['auto_retries'], 0)

    def test_their_fallback_works_again(self):
        self.model(THEIRS, 'work-api/gpt-6.1-sol')
        self.stopped()
        self.works = True
        self.app._fallback_health.seen.clear()
        self.app.check_fallback()
        self.goes_on()

    def limited_then_on(self):
        """A to-do whose first run ended on the limit and whose next one is running: its id, and both runs'."""
        self.stopped()
        with self.app.store.connect() as db:
            ended = db.execute('SELECT job_id FROM preparation_runs').fetchone()[0]
        self.model('anthropic/claude-sonnet-5-5')
        self.goes_on()
        row = self.rows()[0]
        self.assertNotEqual(row['job_id'], ended)
        return row['suggestion_id'], ended, row['job_id']

    def intent(self, run, carries, call='c1', action='prepare'):
        with self.app.store.connect() as db:
            return preparation_state.tool_intent(db, {'job_id': run, 'call_id': call, 'tool': 'assistant_signals', 'tool_action': action,
                                                      'params': {'action': action, 'args': {'job_id': carries}}}, timeutil.now())

    def save(self, sid, carries):
        return self.app.action('prepare', {'suggestion_id': sid, 'job_id': carries, 'body': 'The draft is ready.', 'outcome': 'answered', 'reply': '144'})

    def test_a_save_with_the_ended_runs_id_counts_for_the_run_that_makes_it(self):
        sid, ended, running = self.limited_then_on()
        self.assertTrue(self.intent(running, ended)['active'])
        self.save(sid, ended)
        self.assertEqual([(r['job_id'], r['status'], r['auto_retries']) for r in self.rows()], [(running, 'done', 0)])  # saved at once: no retry, no second answer

    def test_a_blocker_with_the_ended_runs_id_too(self):
        sid, ended, running = self.limited_then_on()
        self.intent(running, ended, action='preparation_blocked')
        self.app.action('preparation_blocked', {'suggestion_id': sid, 'job_id': ended, 'reason': 'Which price?', 'details': 'No price anywhere.'})
        self.assertEqual([(r['job_id'], r['status']) for r in self.rows()], [(running, 'blocked')])

    def test_an_ended_runs_own_late_save_stays_refused(self):
        sid, ended, running = self.limited_then_on()
        self.assertFalse(self.intent(ended, ended)['active'])
        for prepare in (lambda: None, lambda: self.intent(running, running)):  # the running one makes no save, or one with its own id
            prepare()
            with self.assertRaisesRegex(ValueError, 'already-running turn'):
                self.save(sid, ended)
        self.intent(running, 'someone-else', 'c2')
        with self.assertRaisesRegex(ValueError, 'already-running turn'):
            self.save(sid, 'someone-else')
        self.assertEqual(self.rows()[0]['status'], 'running')

    def test_included_ai_stands_in(self):
        self.stopped()
        self.model(THEIRS, 'included/gpt-6-luna')
        self.works = True
        self.step()
        self.assertEqual(self.asked, [])  # not before it was seen to work
        self.app.check_fallback()
        self.goes_on()

    def test_the_main_model_is_another_one(self):
        self.stopped()
        self.model('anthropic/claude-sonnet-5-5')
        self.goes_on()

    def test_included_ai_has_room_again(self):
        self.model('included/gpt-6-luna')
        month = {'used': 10.0, 'drafts_used': 0.0, 'cap': 10.0, 'resets_at': time.time() + 9 * DAY, 'used_up': True}
        self.app.included_budget = lambda fresh=False: month
        self.app.included_budget_seen = (time.monotonic(), month)
        self.stopped()
        self.app.included_budget_seen = (time.monotonic(), {**month, 'cap': 30.0, 'used_up': False})
        self.goes_on()

    def test_included_ai_used_up_reads_as_a_rate_limit(self):
        """OpenClaw's word for its proxy's refusal: the to-do tried once more a minute later and then stayed stuck."""
        self.model('included/gpt-6-luna')
        month = {'used': 10.0, 'drafts_used': 0.0, 'cap': 10.0, 'resets_at': int(time.time()) + 9 * DAY, 'used_up': True}
        self.app.included_budget = lambda fresh=False: month
        receipt = {'status': 'error', 'error': 'rate_limited', 'retry_at': int(time.time()) + 600}
        self.assertEqual(self.app.note_usage_limit(receipt), month['resets_at'])
        self.assertEqual(receipt['error'], 'usage_limited')
        month['used_up'], self.app.usage_limit = False, None  # with room it is a busy moment, tried again soon
        receipt = {'status': 'error', 'error': 'rate_limited', 'retry_at': int(time.time()) + 600}
        self.assertIsNone(self.app.note_usage_limit(receipt))
        self.assertEqual(receipt['error'], 'rate_limited')

    def test_the_ones_from_before_an_update_go_on_a_few_at_a_time(self):
        self.stopped(9)
        self.app = self.start()  # a new version: it knows of no limit
        self.full = False
        for going in (1, 2, 3, 3, 3):  # one per round, never more than preparation_concurrency at once
            self.step()
            self.assertEqual(len(self.asked), going)
        sid = self.app.store.suggest('task:new', 'A new one', 'I can draft this.', [1])['id']
        self.app.store.decide(sid, 'accept', '', 'click-new', 'dashboard')
        self.step()
        self.assertEqual(len(self.asked), 4)  # what the owner asks now still has its place
        self.assertEqual({r['suggestion_id'] for r in self.rows() if r['status'] != 'queued'} & {sid}, {sid})
        self.assertFalse(any(h['why'] == 'limit' for h in self.app.store.preparation_holds.values()))

    def test_still_at_the_limit_after_a_start_only_the_first_ones_find_out(self):
        self.stopped(9)
        self.app = self.start()
        self.step(10)
        self.assertLessEqual(len(self.asked), 2)
        self.assertEqual({r['error'] for r in self.rows()}, {'usage_limited'})

    def pressed(self, key, choice='accept', source='dashboard', sid=None):
        sid = sid or self.app.store.suggest(f'task:{key}', f'Prepare draft {key}', 'I can draft this.', [1])['id']
        self.app.store.decide(sid, choice, 'Make it shorter' if choice == 'other' else '', key, source)
        return sid

    def later(self, seconds):
        """The limit was heard, and the last try made, this much longer ago."""
        for name in ('usage_limit', 'limit_try'):
            if getattr(self.app, name, None):
                setattr(self.app, name, {**getattr(self.app, name), 'at': getattr(self.app, name)['at'] - seconds})

    def test_what_the_owner_presses_at_a_limit_is_tried_at_once(self):
        self.reset = model_budget.LIMIT_WAIT
        self.stopped(2)
        self.later(120)  # both were pressed before it was heard
        with self.app.store.connect() as db:
            db.execute("UPDATE decisions SET created_at=?", ('2026-01-01T00:00:00+00:00',))
        self.step(2)
        self.assertEqual(self.asked, [])
        sid, self.full = self.pressed('now'), False
        self.step()
        self.assertEqual(len(self.asked), 1)
        self.assertEqual({r['suggestion_id'] for r in self.rows() if r['status'] == 'running'}, {sid})
        self.assertTrue(self.app.background_pause())  # nothing else goes before it is known
        run = next(r['job_id'] for r in self.rows() if r['status'] == 'running')
        self.intent(run, run)
        self.save(sid, run)  # its save closes it: nobody asks how that run ended any more
        self.step()
        self.assertIsNone(self.app.background_pause(owner=True))
        self.assertEqual(len(self.asked), 3)  # it went through: what waited goes on, half an hour early

    def test_still_at_the_limit_a_press_is_one_try_a_minute(self):
        self.stopped()
        self.later(120)
        first = self.pressed('one')
        self.step(4)
        self.assertEqual(len(self.asked), 1)
        self.assertEqual({r['error'] for r in self.rows()}, {'usage_limited'})
        with self.app.store.connect() as db:  # said after the limit was heard again, within the same minute
            db.execute("UPDATE decisions SET created_at='2026-01-01T00:00:00+00:00'")
        self.pressed('word', 'other', sid=first)
        self.app.usage_limit['at'] -= 30
        self.step(3)
        self.assertEqual(len(self.asked), 1)
        self.later(61)
        self.step(3)
        self.assertEqual(len(self.asked), 2)  # a word in the chat of one that waits

    def test_only_the_owners_press_and_not_at_the_end_of_included_ais_month(self):
        self.stopped()
        self.later(120)
        with self.app.store.connect() as db:
            db.execute("UPDATE decisions SET created_at='2026-01-01T00:00:00+00:00'")
        self.pressed('auto', source='auto')
        self.step(2)
        self.assertEqual(self.asked, [])
        self.app.usage_limit['month'] = True
        self.pressed('mine')
        self.step(2)
        self.assertEqual(self.asked, [])

    def test_a_wait_without_a_known_reset_runs_out(self):
        self.reset = model_budget.LIMIT_WAIT
        self.stopped()
        self.app = self.start()
        self.step(3)
        self.assertEqual(self.asked, [])

    def test_a_model_picked_for_the_chat_is_not_answered_by_a_fallback(self):
        self.model(THEIRS, 'work-api/gpt-6.1-sol')
        self.stopped()
        self.works = True
        self.app._fallback_health.seen.clear()
        self.app.check_fallback()
        with mock.patch.object(self.app, 'chat_turn_args', return_value={'provider': 'openai', 'model': 'gpt-6.1-sol'}):
            self.step(3)
            self.assertEqual(self.asked, [])
            self.assertEqual({h['why'] for h in self.app.store.preparation_holds.values()}, {'limit'})
        self.goes_on()


if __name__ == '__main__':
    unittest.main()
