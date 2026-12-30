"""The first review digs until it has something to show. It starts with the week's most promising signals (whatever
their age within the week, no 48-hour cutoff), then goes on a batch at a time, at once, until it has FIRST_DIG_CARDS
to-dos, has looked through the week, or used FIRST_DIG_USAGE percent of the 5-hour window (FIRST_DIG_SIGNALS signals
on a sign-in without usage windows). A failed first review comes back within the backoff (at most five minutes), also
when its runtime reported a failure after the work was saved; a usage limit holds it until the reset. No Gateway,
nothing is sent."""
import datetime as dt, importlib.util, json, tempfile, time, unittest
from pathlib import Path
from unittest.mock import patch
from pinned import pinned
from seams import flag_off, patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('first_review_dig_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class Runner:
    def __init__(self, *results): self.results = list(results); self.requests = []
    def __call__(self, request):
        self.requests.append(request)
        result = self.results.pop(0)
        return result if isinstance(result, dict) else {'status': result}


def mail(source_id, sender='Sam <sam@example.org>', hours_ago=2, labels=()):
    when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours_ago)).isoformat()
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': when, 'title': 'Hello',
            'body': 'Text', 'metadata': {'from': sender, 'to': 'me@example.com', 'labels': list(labels), 'thread_id': source_id}, 'deleted': False}


class FirstReviewDig(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.batch_review_on = lambda: False  # the agent turn (batched runs: test_review_batch_calls.py)
        # Reviews on, as on a hosted Machine right after it turned them on by itself
        self.app.config = {'accounts': [{'id': 'gateway', 'service': 'gateway'}, {'id': 'work', 'service': 'gmail', 'email': 'me@example.com'}],
                           'review_worker': {'enabled': True}, 'delivery_enabled': True,
                           'history_days': 0}  # the week alone: the month after it is test_look_back_now.py's
        a.Store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'me@example.com'}]
        self.addCleanup(setattr, a.Store, 'accounts', [])
        for name, value in (('has_model', True), ('openclaw_model', 'claude-cli/claude-opus-5-5')):
            p = patch_everywhere(a, name, return_value=value); p.start(); self.addCleanup(p.stop)
        self.app.model_usage = None  # an API key or a sign-in that reports no windows, unless a test sets them

    def later(self, minutes):
        return patch_everywhere(a, 'now', return_value=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=minutes)).isoformat(timespec='seconds'))

    def step(self, runner, minutes=0):
        with self.later(minutes):
            return self.app.review_step(runner)

    def runs(self):
        with self.store.connect() as db: return [dict(r) for r in db.execute('SELECT * FROM review_runs ORDER BY started_at')]

    def review(self, minutes, cards=0, status='ok', save=True, receipt=None, counted=None):
        """The running review sees its batch, saves `cards` to-dos (each one shows at once) and saves the batch (or not),
        then ends with `status` (`counted`: what the run counts as, when not that)."""
        run = self.runs()[-1]
        with self.later(minutes):
            claim = self.store.begin_analysis(['work'], 120, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
            ids = [e['id'] for e in claim['events']]
            for n in range(cards):
                self.store.suggest(f'{run["run_id"]}-{n}', f'Reply {n}', 'Asked.', [ids[n]])
            if save and ids:
                with self.store.connect() as db:
                    db.execute('UPDATE events SET analyzed_version=version WHERE id IN (' + ','.join('?' * len(ids)) + ')', ids)
                    db.execute("UPDATE analyses SET status='complete',finished_at=? WHERE id=?", (a.now(), claim['analysis_id']))
        self.assertEqual(self.step(Runner(receipt or status), minutes), counted or status)
        return ids

    def dig(self, minutes=0):
        with self.later(minutes), self.store.connect() as db:
            return self.app.first_dig(db)

    def test_the_quick_review_takes_the_weeks_most_promising_whatever_their_age(self):
        # 2026-10-27/28: three of six new Machines got no to-do from their quick review: the 48 hours it looked at held
        # one message or a few newsletters, while people waiting on the owner wrote days earlier
        news = [mail(f'news{n}', 'Shop <news@shop.example>', hours_ago=1, labels=['CATEGORY_PROMOTIONS']) for n in range(30)]
        asks = [mail(f'ask{n}', f'P{n} <p{n}@example.org>', hours_ago=24 * (3 + n)) for n in range(3)]
        old = [mail('old', hours_ago=24 * 9)]
        self.store.commit_page('work', {}, news + asks + old)
        self.assertEqual(self.step(Runner('admitted')), 'admitted')
        run = self.runs()[0]
        self.assertEqual((run['window_hours'], run['budget'], run['planned']), (a.PREVIEW_DAYS * 24, a.QUICK_LOOK_SIGNALS, a.QUICK_LOOK_SIGNALS))
        claim = self.store.begin_analysis(['work'], 120, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
        with self.store.connect() as db:
            names = {i: s for i, s in db.execute('SELECT id,source_id FROM events')}
        order = [names[e['id']] for e in claim['events']]
        self.assertEqual(len(order), a.QUICK_LOOK_SIGNALS)  # the same small batch, not more reading
        # who waits on the owner first: the one waiting longest leads (its draft is ready on arrival), then newest first
        self.assertEqual(order[:3], ['ask2', 'ask0', 'ask1'])
        self.assertNotIn('old', order)  # never past the week

    def test_a_quick_review_with_no_to_do_digs_on_at_once_until_the_week_is_looked_through(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(45)])
        self.step(Runner('admitted'))
        self.review(2)  # nothing found
        # The next batch at once: no gap, no waiting for 40 signals or for the oldest to wait an hour
        self.assertEqual(self.step(Runner('admitted'), 2), 'admitted')
        nxt = self.runs()[1]
        self.assertEqual((nxt['window_hours'], nxt['budget'], nxt['promising'], nxt['planned']), (None, a.FIRST_LOOK_NEXT_SIGNALS, 1, 25))
        self.review(4)
        self.assertEqual(self.dig(4), {'done': 'covered'})  # (b) the whole week looked through
        self.assertIsNone(self.step(Runner(), 5))
        with self.store.connect() as db:
            self.assertEqual(a.first_cards_report(db, self.app.config['accounts'])['dig'], 'covered')

    def test_restart_mailbox_and_live_arrival_keep_one_quick_review(self):
        with pinned('2026-12-16T12:00:00+00:00') as clock:
            self.app.config['review_worker']['enabled'] = False
            self.app.config['accounts'].append({'id': 'home', 'service': 'gmail'})
            self.app.watch_first_look()
            self.store.commit_page('home', {'mode': 'bootstrap'}, [])
            old = {**mail('old'), 'occurred_at': a.now()}
            self.store.commit_page('work', None, [old], history=True)
            self.assertFalse(self.app.review_wake.is_set())
            self.assertIsNone(self.app.review_step(Runner()))

            self.store.commit_page('work', {'mode': 'incremental'}, [{**old, 'source_id': 'first'}])
            self.assertTrue(self.app.review_wake.is_set())
            warm = Runner('admitted')
            self.assertEqual(self.app.review_step(warm), 'admitted')
            first, = self.runs()
            self.assertEqual(first['planned'], 1)
            claim = self.store.begin_analysis(['work', 'home'], 120, a.REVIEW_SESSION_PREFIX + first['run_id'], first['run_id'])
            self.assertEqual(len(claim['events']), 1)  # even recent history is not eligible

            clock.move(seconds=5)
            restart = object.__new__(a.App)
            restart.config = {**self.app.config, 'review_worker': {'enabled': True}}  # activation and restart
            restart.store = a.Store(self.store.path)
            restart.batch_review_on = lambda: False
            restart.watch_first_look()
            self.assertIsNone(getattr(restart.store, 'first_look_wake', None))
            poll = Runner('running', 'ok')
            self.assertEqual(restart.review_step(poll), 'running')
            self.assertEqual([(r['action'], r['job_id']) for r in poll.requests], [('status', first['run_id'])])

            for account in ('work', 'home'):
                self.assertEqual(restart.store.commit_page(account, {'mode': 'incremental'}, [
                    {**old, 'source_id': 'during', 'account_id': account}]), 1)
            restart.store.finish_analysis(claim['analysis_id'], '', a.REVIEW_SESSION_PREFIX + first['run_id'], first['run_id'])
            self.assertEqual(restart.review_step(poll), 'ok')
            clock.move(seconds=4)
            self.assertEqual(restart.review_step(Runner('admitted')), 'admitted')
            quick, follow = self.runs()
            self.assertEqual((quick['run_id'], follow['promising'], follow['window_hours'], follow['planned']),
                             (first['run_id'], 1, None, 2))

    def test_summary_waits_for_the_last_batch_receipt(self):
        with pinned('2026-12-16T12:00:00+00:00') as clock:
            self.store.commit_page('work', {}, [{**mail('first'), 'occurred_at': a.now()}])
            self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
            run, = self.runs()
            session = a.REVIEW_SESSION_PREFIX + run['run_id']
            claim = self.store.begin_analysis(['work'], 120, session, run['run_id'])
            self.store.finish_analysis(claim['analysis_id'], '', session, run['run_id'])
            live = self.app.review_live()
            self.assertEqual(live['first_dig']['read'], 1)
            self.assertIsNone(live['first_look_end'])
            self.assertIsNone(self.app.first_look_done())

            clock.move(seconds=4)
            self.assertEqual(self.app.review_step(Runner('ok')), 'ok')
            ended = self.app.review_live()
            self.assertIsNone(ended['first_dig'])
            summary = self.app.first_look_done()
            self.assertEqual(ended['first_look_end'], summary['at'])
            self.assertEqual(summary['kinds'], {'email': 1})

    def test_a_first_look_that_runs_out_of_time_after_failing_still_says_it_failed(self):
        with pinned('2026-12-16T12:00:00+00:00') as clock:
            self.store.commit_page('work', {}, [{**mail('first'), 'occurred_at': a.now()}])
            self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
            clock.move(seconds=4)
            self.assertEqual(self.app.review_step(Runner('error')), 'error')
            self.assertTrue(self.app.review_live()['first_dig']['failing'])
            self.assertIsNone(self.app.first_look_done())
            clock.move(hours=a.FIRST_DIG_HOURS + 1)
            ended = self.app.review_live()
            summary = self.app.first_look_done()
            self.assertEqual(ended['first_look_end'], summary['at'])
            self.assertTrue(summary['failed'])

    def test_the_dashboard_sees_one_count_over_the_week_also_between_batches(self):
        # 2026-11-04: a small Outlook mailbox showed "0 of 20 signals", then the sleepy All clear while the first look
        # was still digging, a batch at a time: between batches nothing said it was still looking
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(70)])
        with self.store.connect() as db:
            self.assertIsNone(self.app.first_dig_live(db))  # no first look yet
        self.step(Runner('admitted'))
        with self.store.connect() as db:
            live = self.app.first_dig_live(db)
        self.assertEqual((live['read'], live['total'], live['todos'], live['goal'], live['pace']),
                         (0, 70, 0, a.FIRST_DIG_CARDS, a.FIRST_DIG_PACE_SECONDS))
        self.review(2)
        with self.later(2), self.store.connect() as db:  # between batches: still digging, the count kept
            live = self.app.first_dig_live(db)
        self.assertEqual((live['read'], live['total'], live['todos']), (20, 70, 0))
        self.assertGreaterEqual(live['pace'], 1)
        with self.later(2):
            self.assertEqual(self.app.review_live()['first_dig']['read'], 20)
        self.step(Runner('admitted'), 2)
        self.review(4, cards=3)
        with self.later(4), self.store.connect() as db:  # found its to-dos: it stopped, the dashboard shows the ending
            self.assertIsNone(self.app.first_dig_live(db))
            self.assertEqual(self.app.first_dig(db), {'done': 'cards'})

    def test_the_rest_of_the_week_up_to_half_a_batch_more_goes_in_one_batch(self):
        # 2026-11-04: 106 signals went as 20, 40, 40 and 6; the batch of 6 still took a whole turn and its start (51 s)
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 2 + 1) for n in range(a.QUICK_LOOK_SIGNALS + a.FIRST_LOOK_NEXT_SIGNALS + a.FIRST_LOOK_TAIL_SIGNALS)])
        self.step(Runner('admitted'))
        self.review(2)
        self.step(Runner('admitted'), 2)
        nxt = self.runs()[1]
        self.assertEqual((nxt['planned'], nxt['budget']), (60, 60))  # all that is left, not 40 and then 20
        claim = self.store.begin_analysis(['work'], 120, a.REVIEW_SESSION_PREFIX + nxt['run_id'], nxt['run_id'])
        self.assertEqual(len(claim['events']), 60)
        # one more than that: batches of 40 as before
        self.assertEqual(a.first_look_batch(a.FIRST_LOOK_NEXT_SIGNALS + a.FIRST_LOOK_TAIL_SIGNALS + 1), a.FIRST_LOOK_NEXT_SIGNALS)
        self.assertEqual(a.first_look_batch(5), a.FIRST_LOOK_NEXT_SIGNALS)

    def test_the_live_first_looks_names_keep_their_order_as_batches_come(self):
        # 2026-12-12: the newest batch's names came first, so two names swapped places between polls and the line flashed
        self.store.commit_page('work', {}, [mail('b1', 'Ada Stone <ada@example.org>', 1), mail('b2', 'Ben Cole <ben@example.org>', 2),
                                            mail('b3', 'Cy Park <cy@example.org>', 3)])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}

            def claim(name, at, *sources):
                db.execute("INSERT INTO analyses(id,started_at,items,status,owner_run) VALUES(?,?,?,'running','run-1')",
                           (name, at, json.dumps([{'id': ids[s], 'read': 'people'} for s in sources])))
            claim('first', '2026-12-12T12:43:27+00:00', 'b2', 'b1')
            self.assertEqual(self.store.first_look_names(db, ['run-1']), ['Ben', 'Ada'])
            claim('next', '2026-12-12T12:43:54+00:00', 'b3', 'b1')  # the next batch: its names go after, never first
            self.assertEqual(self.store.first_look_names(db, ['run-1']), ['Ben', 'Ada', 'Cy'])
            claim('same-time', '2026-12-12T12:43:54+00:00', 'b3')  # a tie on the start: claim order decides, every poll
            self.assertEqual(self.store.first_look_names(db, ['run-1']), ['Ben', 'Ada', 'Cy'])

    def test_the_live_first_look_names_who_it_reads_about_and_its_first_to_do(self):
        # The live first look: a few names from the batch it reads now (as the Graph knows them, never the owner or an
        # address), whether it reads only mail, and the first to-do's title once saved. Never a word of a message.
        people = [mail('a1', 'Mila Hart <mila@acme-freight.example>', 1), mail('a2', 'Jonah Reyes <jonah@example.org>', 2),
                  mail('a3', 'noreply@shop.example', 3), mail('own', 'Robin <me@example.com>', 4)]
        people[3]['metadata']['to'] = 'Caspian <caspian@example.net>'
        self.store.commit_page('work', {}, people + [mail(f'm{n}', f'P{n} Lane <p{n}@example.org>', hours_ago=n + 5) for n in range(30)])
        with self.store.connect() as db:
            db.isolation_level = None
            a.graph.build(db, self.app.config, a.now())
        self.step(Runner('admitted'))
        with self.store.connect() as db:
            live = self.app.first_dig_live(db)
        self.assertEqual((live['unit'], live['names'], live['first']), ('email', [], None))  # nothing claimed yet
        run = self.runs()[-1]
        claim = self.store.begin_analysis(['work'], 120, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
        with self.store.connect() as db:
            live = self.app.first_dig_live(db)
        self.assertLessEqual(len(live['names']), a.FIRST_LOOK_NAMES)
        self.assertTrue({'Mila', 'Jonah'} <= set(live['names']), live['names'])
        for name in live['names']:
            self.assertNotIn('@', name)
            self.assertNotIn(name, ('Robin', 'Caspian', 'noreply', 'Hello', 'Text'))  # never the owner, whom they wrote to, an address or the message
        ids = [e['id'] for e in claim['events']]
        self.store.suggest('first-1', 'Send Mila the pricing sheet', 'Mila asked.', [ids[0]])
        with self.store.connect() as db:
            live = self.app.first_dig_live(db)
        self.assertEqual((live['todos'], live['first']['title']), (1, 'Send Mila the pricing sheet'))
        self.assertNotIn('Mila asked.', str(live))
        self.app.config['accounts'].append({'id': 'chat', 'service': 'telegram'})
        with self.store.connect() as db:
            self.assertEqual(self.app.first_dig_live(db)['unit'], 'message')

    def test_the_bar_moves_at_the_last_batchs_time_over_the_batch_that_runs(self):
        # A batch takes about as long whatever its size (its steps, not its signals): 2026-11-04, 20 signals took 135 s and
        # 40 took 91 s, while the bar went on at the first batch's 9 s a signal and stood far behind
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 2 + 1) for n in range(150)])
        self.step(Runner('admitted'))
        self.review(2)  # the quick batch of 20 took 2 minutes
        self.step(Runner('admitted'), 2)
        with self.later(2), self.store.connect() as db:
            self.assertEqual(self.app.first_dig_live(db)['pace'], 3)  # 120 s over the 40 of the batch that runs

    def test_the_worker_looks_often_while_the_first_look_runs_and_starts_its_next_batch_at_once(self):
        self.assertEqual(self.app.review_tick(), a.FIRST_LOOK_TICK_SECONDS)  # its first page is due (App.first_page_due)
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 2 + 1) for n in range(150)])
        self.step(Runner('admitted'))
        self.assertEqual(self.app.review_tick(), a.FIRST_LOOK_TICK_SECONDS)  # its quick batch runs
        self.review(2)
        self.assertEqual(self.app.review_tick(), a.FIRST_LOOK_TICK_SECONDS)  # between batches, still digging
        waits, steps, others = [], [], []
        class Stop:
            def wait(self, seconds):
                waits.append(seconds)
                return len(waits) > 2
        self.app.stop = Stop()
        results = iter(['ok', 'admitted', 'running'])
        self.app.review_step = lambda: steps.append('step') or next(results)
        self.app.fresh_usage = lambda: steps.append('usage')
        for name in ('profile_step', 'first_profile_step', 'orgs_backfill_step', 'share_history_step', 'recap_step'):
            setattr(self.app, name, lambda name=name: others.append(name))
        self.app.review_worker()
        self.assertEqual(waits[:2], [a.FIRST_LOOK_TICK_SECONDS] * 2)
        # a batch ended: the usage read again, the next one started in the same round, then checked a tick later
        self.assertEqual(steps, ['step', 'usage', 'step', 'step'])
        self.assertEqual(others.count('profile_step'), 1)  # the other steps keep their own 15 s
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'cards')", (a.now(),))
            db.execute("UPDATE review_runs SET status='ok',finished_at=?", (a.now(),))
        self.assertEqual(self.app.review_tick(), a.REVIEW_TICK_SECONDS)  # done digging: back to the usual pace

    def test_the_first_looks_reviewer_is_asked_to_keep_its_steps_few(self):
        prompt = a.review_prompt('r1', ['work'], first_look=True)
        self.assertIn('call status and begin_analysis in one step', prompt)
        self.assertIn('Save each to-do with suggest as soon as it is checked', prompt)
        self.assertNotIn('call status and begin_analysis in one step', a.review_prompt('r1', ['work']))

    def test_a_batch_saved_while_its_run_still_ends_keeps_the_total(self):
        # 2026-11-04: "20 of 82 signals", then "22 of 102": a saved batch had left the week's unread signals while
        # its run had not ended yet, so it was in neither count for a moment
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(70)])
        self.step(Runner('admitted'))
        run = self.runs()[-1]
        claim = self.store.begin_analysis(['work'], 120, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
        ids = [e['id'] for e in claim['events']]
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version WHERE id IN (' + ','.join('?' * len(ids)) + ')', ids)
            db.execute("UPDATE analyses SET status='complete',finished_at=? WHERE id=?", (a.now(), claim['analysis_id']))
            self.assertEqual(db.execute('SELECT status FROM review_runs WHERE run_id=?', (run['run_id'],)).fetchone()[0], 'running')
            live = self.app.first_dig_live(db)
        self.assertEqual((live['read'], live['total']), (20, 70))

    def test_a_big_week_counts_toward_the_first_looks_share_not_the_whole_week(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 4 + 1) for n in range(500)])
        self.step(Runner('admitted'))
        with self.store.connect() as db:
            self.assertEqual(self.app.first_dig_live(db)['total'], a.FIRST_DIG_SIGNALS)

    def test_it_stops_digging_at_three_to_dos(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(70)])
        self.step(Runner('admitted'))
        self.review(2, cards=1)
        self.assertEqual(self.dig(2), {'cards': 1, 'left': 50})
        self.step(Runner('admitted'), 2)
        self.review(4, cards=2)
        self.assertEqual(self.dig(4), {'done': 'cards'})  # (a) three to-dos
        # The rest of the week goes in the regular reviews, at their own pace
        self.assertIsNone(self.step(Runner(), 5))
        self.assertEqual(len(self.runs()), 2)

    def test_it_stops_digging_at_its_share_of_the_five_hour_window(self):
        reset = time.time() + 3 * 3600
        self.app.model_usage = [{'provider': 'anthropic', 'windows': [{'label': '5h', 'used': 10, 'reset': reset}]}]
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(100)])
        self.step(Runner('admitted'))  # the window stood at 10% when the first review started
        self.review(2)
        self.app.model_usage[0]['windows'][0]['used'] = 69
        self.assertIn('left', self.dig(2))  # 59% of the window so far: on
        self.app.model_usage[0]['windows'][0]['used'] = a.FIRST_DIG_USAGE + 10
        self.assertEqual(self.dig(3), {'done': 'usage'})  # (c) 60% of the 5-hour window
        self.assertIsNone(self.step(Runner(), 4))

    def test_a_window_that_reset_since_counts_whole(self):
        self.app.model_usage = [{'provider': 'anthropic', 'windows': [{'label': '5h', 'used': 50, 'reset': time.time() + 600}]}]
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(100)])
        self.step(Runner('admitted'))
        self.review(2)
        self.app.model_usage = [{'provider': 'anthropic', 'windows': [{'label': '5h', 'used': 30, 'reset': time.time() + 5 * 3600}]}]
        self.assertIn('left', self.dig(3))
        self.app.model_usage[0]['windows'][0]['used'] = a.FIRST_DIG_USAGE
        self.assertEqual(self.dig(3), {'done': 'usage'})

    def test_without_usage_windows_it_stops_at_a_matching_number_of_signals(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 2 + 1) for n in range(a.FIRST_DIG_SIGNALS + 40)])
        self.step(Runner('admitted'))
        minutes = 2
        for _ in range((a.FIRST_DIG_SIGNALS - a.QUICK_LOOK_SIGNALS) // a.FIRST_LOOK_NEXT_SIGNALS):
            self.review(minutes)
            self.assertEqual(self.step(Runner('admitted'), minutes), 'admitted')
            minutes += 2
        self.review(minutes)
        self.assertEqual(self.dig(minutes), {'done': 'usage'})
        self.assertEqual(sum(r['planned'] for r in self.runs()), a.FIRST_DIG_SIGNALS)

    def test_runs_the_provider_refused_for_a_limit_do_not_use_the_first_looks_share(self):
        # 2026-12-06: a key that refused every turn ended the first look as "used its share" after four refused runs,
        # and the dashboard said nothing came in from the past week
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 2 + 1) for n in range(a.FIRST_DIG_SIGNALS + 40)])
        self.step(Runner('admitted'))
        self.review(2)
        with self.store.connect() as db:
            start = db.execute('SELECT min(started_at) FROM review_runs').fetchone()[0]
            for n, error in enumerate(('rate_limited', 'usage_limited') * 4):
                db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,error,planned,promising) "
                           "VALUES(?,'error',?,?,?,?,?,1)", (f'refused{n}', start, start, start, error, a.FIRST_LOOK_NEXT_SIGNALS))
            self.assertFalse(self.app.first_dig_spent(db, start))
            # nor do runs that broke otherwise: what they set out to read was not read (2026-12-23)
            db.execute("UPDATE review_runs SET error='runtime_error' WHERE run_id LIKE 'refused%'")
            self.assertFalse(self.app.first_dig_spent(db, start))

    def test_on_included_ai_it_reads_the_whole_week_and_an_own_key_stops_at_its_share(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 4 + 1) for n in range(a.FIRST_DIG_SIGNALS + 60)])
        self.step(Runner('admitted'))
        self.review(1)
        with self.store.connect() as db:
            start = db.execute('SELECT min(started_at) FROM review_runs').fetchone()[0]
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,promising) VALUES('ran','ok',?,?,?,1)", (start,) * 3)
            read = lambda count: db.execute("INSERT OR REPLACE INTO analyses(id,status,started_at,items,owner_run) VALUES('read','complete',?,?,'ran')",
                                            (start, json.dumps([{'id': n} for n in range(count)])))
            for model, most in (('included/gpt-6-luna', 1000), ('anthropic/claude-opus-5-5', a.FIRST_DIG_SIGNALS)):
                with self.subTest(model=model), patch('models.openclaw_model', return_value=model):
                    read(most - a.QUICK_LOOK_SIGNALS - 1)
                    self.assertFalse(self.app.first_dig_spent(db, start))
                    read(most - a.QUICK_LOOK_SIGNALS)
                    self.assertTrue(self.app.first_dig_spent(db, start))

    def test_a_batch_that_ends_unfinished_goes_again_within_seconds_and_counts_once(self):
        # 2026-12-23, a new sign-up: one batch of 40 ended ok without finishing, waited a minute, and counted as 160 of the
        # 300 signals (its 40, and 120 for the run that took it again), so the look ended as "usage" after 180
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 2 + 1) for n in range(225)])
        self.step(Runner('admitted'))
        self.review(1)
        self.assertEqual(self.step(Runner('admitted'), 1), 'admitted')
        with self.assertLogs(a.LOG, 'ERROR'):
            lost = self.review(3, save=False)  # ends ok, its batch unfinished
        self.assertIsNone(self.step(Runner('admitted'), 3))  # not in the same moment
        self.assertEqual(self.step(Runner('admitted'), 3 + 6 / 60), 'admitted')
        self.assertEqual(self.review(4), lost)  # the same batch
        minutes = 4
        while 'left' in self.dig(minutes):
            self.assertEqual(self.step(Runner('admitted'), minutes + 2), 'admitted')
            minutes += 3
            self.review(minutes)
        self.assertEqual(self.dig(minutes), {'done': 'covered'})  # all 225 read, not stopped at 180
        with self.store.connect() as db:
            self.assertEqual(a.first_cards_report(db, self.app.config['accounts'])['batch_reasons'], {'unfinished': 1})

    def test_the_report_counts_what_went_differently_as_fixed_codes(self):
        from machine.app.first_look import LOOK_REASONS, look_reasons
        self.app.note_look_reason('too_long')
        self.app.note_look_reason('too_long')
        self.app.note_look_reason('cut')
        with self.store.connect() as db:
            marks = {name: (at, detail) for name, at, detail in db.execute('SELECT name,at,detail FROM milestones')}
        found = look_reasons(marks, [None, 'usage_limited', 'rate_limited', 'runtime_error'], 1)
        self.assertEqual(found, {'too_long': 2, 'cut': 1, 'unfinished': 1, 'usage': 2, 'error': 1})
        self.assertEqual(tuple(found), LOOK_REASONS)
        self.assertEqual(look_reasons({}, [None], 0), {})

    def test_a_first_look_ended_on_refused_runs_digs_again_once_the_ai_answers(self):
        # 2026-12-06: before refused runs stopped counting, a key that refused every turn ended the first look as
        # "used its share" with no to-do. It digs again, once, when the AI answers (another key, Included AI), with a
        # day of its own; a look that really used its share or found a to-do stays ended.
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 2 + 1) for n in range(a.FIRST_DIG_SIGNALS + 40)])
        self.step(Runner('admitted'))
        self.review(2)
        check = lambda ok: db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) VALUES('model_check',?,?)",
                                      (a.now(), json.dumps({'model': 'm', 'ok': ok})))
        with self.store.connect() as db:
            start = db.execute('SELECT min(started_at) FROM review_runs').fetchone()[0]
            for n in range(8):
                db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,error,planned,promising) "
                           "VALUES(?,'error',?,?,?,'rate_limited',?,1)", (f'refused{n}', start, start, start, a.FIRST_LOOK_NEXT_SIGNALS))
            # as the release before this fix stored it
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'usage')", (start,))
            check(False)
        self.assertEqual(self.dig(3), {'done': 'usage'})  # the AI still refuses: it waits
        with self.store.connect() as db:
            check(True)
        dig = self.dig(60 * (a.FIRST_DIG_HOURS + 2))  # long after the first try: the reopened look has its own day
        self.assertEqual(dig['cards'], 0)
        self.assertGreater(dig['left'], 0)
        with self.store.connect() as db:
            reopened = json.loads(db.execute("SELECT detail FROM milestones WHERE name='first_dig_reopened'").fetchone()[0])
            self.assertEqual(reopened, {'why': 'usage', 'at': start})  # the ending it replaced is kept
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'usage')", (a.now(),))
        self.assertEqual(self.dig(60 * (a.FIRST_DIG_HOURS + 3)), {'done': 'usage'})  # once only

    def test_a_first_look_that_really_used_its_share_or_found_a_to_do_stays_ended(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n / 2 + 1) for n in range(a.FIRST_DIG_SIGNALS + 40)])
        self.step(Runner('admitted'))
        self.review(2, cards=1)
        with self.store.connect() as db:
            start = db.execute('SELECT min(started_at) FROM review_runs').fetchone()[0]
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,error,planned,promising) "
                       "VALUES('refused','error',?,?,?,'rate_limited',40,1)", (start, start, start))
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'usage')", (start,))
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('model_check',?,?)", (a.now(), json.dumps({'ok': True})))
        self.assertEqual(self.dig(3), {'done': 'usage'})  # it found a to-do
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET created_at='2000-01-01T00:00:00+00:00'")  # from before the first look
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,planned,promising) "
                       "VALUES('ran','ok',?,?,?,?,1)", (start, start, start, a.FIRST_DIG_SIGNALS))
            db.execute("INSERT INTO analyses(id,status,started_at,items,owner_run) VALUES('read','complete',?,?,'ran')",
                       (start, json.dumps([{'id': n} for n in range(a.FIRST_DIG_SIGNALS)])))
        self.assertEqual(self.dig(3), {'done': 'usage'})  # runs that answered used the share

    def test_an_install_whose_first_review_was_long_ago_does_not_start_digging(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(60)])
        self.step(Runner('admitted'))
        self.review(2)
        self.assertEqual(self.dig(60 * (a.FIRST_DIG_HOURS + 1)), {'done': 'expired'})

    def test_a_first_review_a_claude_plan_reported_as_failed_is_not_left_hanging(self):
        # 2026-10-27, a hosted Machine on a Claude plan: the quick review and the next one each saved their batch, then
        # the runtime reported the silent NO_REPLY ending as runtime_error (receipts from before silent_end). No
        # review ever ended ok and nothing was left to review, so nothing ran for nine hours; the report said failed.
        # A first look's batch that was saved is a finished pass now, whatever the runtime said after it.
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(30)])
        self.step(Runner('admitted'))
        with self.assertLogs(a.LOG, 'WARNING') as logs:
            self.review(8, cards=1, status='error', counted='ok')  # saved, reported failed
        self.assertIn('error=runtime_error phase=runtime saved_claims=1 counted=ok', '\n'.join(logs.output))
        first = self.runs()[0]
        self.assertEqual((first['status'], first['error'], first['last_error']), ('ok', None, 'runtime_error'))
        with self.store.connect() as db:  # the error class still reaches the error reports
            self.assertEqual(db.execute("SELECT kind FROM error_feed WHERE source='review'").fetchall()[0][0], 'runtime_error')
        # Signals of the week left: the next batch comes at once, no backoff as after a failure
        self.assertEqual(self.step(Runner('admitted'), 8), 'admitted')
        with self.assertLogs(a.LOG, 'WARNING'):
            self.review(10, status='error', counted='ok')
        # Nothing of the week left: the first review is done, and the report says the quick look went well
        self.assertEqual(self.dig(13), {'done': 'covered'})
        self.assertIsNone(self.step(Runner(), 13))
        with self.store.connect() as db:
            report = a.first_cards_report(db, self.app.config['accounts'])
        self.assertEqual((report['quick']['status'], report['quick']['cards'], report['cards']), ('ok', 1, 1))

    def test_a_first_look_pass_that_fails_after_saving_to_dos_keeps_them(self):
        # The to-dos a failed pass saved stay on the list; the pass is tried again only for what it did not save
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(30)])
        self.step(Runner('admitted'))
        run = self.runs()[-1]
        with self.later(2):
            claim = self.store.begin_analysis(['work'], 120, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
            self.store.suggest('kept-1', 'Reply to Sam', 'Asked.', [claim['events'][0]['id']])
        with self.assertLogs(a.LOG, 'WARNING'):
            self.assertEqual(self.step(Runner('error'), 3), 'error')  # its batch not saved: a real failure
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT status FROM suggestions WHERE dedupe_key='kept-1'").fetchone()[0], 'pending')
            self.assertEqual(db.execute("SELECT status FROM analyses").fetchone()[0], 'retryable')
            self.assertEqual(a.first_cards_report(db, self.app.config['accounts'])['cards'], 1)

    def test_a_regular_review_that_fails_after_saving_stays_a_failure(self):
        # Only the first look's passes count as finished that way; afterwards a failure stays one (backoff, ops alert)
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'cards')", (a.now(),))
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(45)])
        self.step(Runner('admitted'))
        with self.assertLogs(a.LOG, 'WARNING'):
            self.review(2, status='error')
        self.assertEqual((self.runs()[0]['status'], self.runs()[0]['error']), ('error', 'runtime_error'))

    def test_a_first_look_that_keeps_failing_says_so(self):
        # The dashboard's first look: "Reading on" while it works, the backoff's "tries again shortly" after a failure,
        # and from the third failure in a row a line that says the tries keep failing (first_dig_live.failing)
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(30)])
        self.step(Runner('admitted'))
        minutes = 0
        for n in range(1, 4):
            with self.assertLogs(a.LOG, 'WARNING'):
                self.review(minutes + 1, status='error', save=False)
            with self.later(minutes + 1), self.store.connect() as db:
                self.assertEqual(self.app.first_dig_live(db)['failing'], n)
            minutes += 1
            while self.step(Runner('admitted'), minutes) != 'admitted':
                minutes += 1
                self.assertLess(minutes, 60)
        self.review(minutes + 1)  # it went well: the line goes
        with self.later(minutes + 1), self.store.connect() as db:
            self.assertEqual(self.app.first_dig_live(db)['failing'], 0)

    def test_a_failed_first_review_comes_back_within_five_minutes_however_often_it_failed(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(30)])
        self.step(Runner('admitted'))
        minutes, gaps = 0, []
        for _ in range(8):
            with self.assertLogs(a.LOG, 'WARNING'):
                self.review(minutes + 1, status='error', save=False)  # failed before it saved anything
            finished = minutes + 1
            minutes = finished
            while self.step(Runner('admitted'), minutes) != 'admitted':
                minutes += 1
                self.assertLess(minutes - finished, 6)
            gaps.append(minutes - finished)
        self.assertEqual(max(gaps), 5)

    def test_a_usage_limit_holds_the_first_review_until_the_reset_and_says_so(self):
        self.store.commit_page('work', {}, [mail(f'm{n}', hours_ago=n + 1) for n in range(30)])
        self.step(Runner('admitted'))
        reset = int(time.time()) + 2 * 3600
        receipt = {'status': 'error', 'error': 'usage_limited', 'error_phase': 'model', 'retry_at': reset}
        self.app.note_usage_limit(receipt)  # what preparation_gateway does with every receipt
        with self.assertNoLogs(a.LOG, 'WARNING'):  # an expected pause, not an error (2026-11-22: it went to the error reports)
            self.review(2, status='error', save=False, receipt=receipt)
        self.assertEqual(self.runs()[0]['error'], 'usage_limited')
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM error_feed WHERE source='review'").fetchone()[0], 0)
            self.assertEqual(self.store.reviews_failing(db), 0)  # no failure: no backoff, no "keeps failing"
        self.assertIsNone(self.step(Runner(), 40))  # held, not retried every few minutes
        self.assertEqual(self.app.model_pause()['until'], reset)  # the dashboard's banner: limit reached, resets then
        self.app.usage_limit['until'] = time.time() - 1  # the reset came
        self.assertIsNone(self.app.model_pause())
        self.assertEqual(self.step(Runner('admitted'), 121), 'admitted')


if __name__ == '__main__':
    unittest.main()
