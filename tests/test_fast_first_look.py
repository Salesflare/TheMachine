"""The quick first look and what the health report says about the way to the first card. On a new install with reviews
off, a quick first look over the newest signals starts as soon as the first page of mail is in; the full first look of
the week follows once the import settled, without reviewing (or carding) the same signals again. Failed tries come
back within minutes. The report holds timestamps, counts and codes only. No Gateway, nothing is sent."""
import datetime as dt, importlib.util, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import models
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('fast_first_look_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from machine.store.decisions import MACHINE_OWN  # noqa: E402
from machine.store.first_look import USEFUL_OWN_KINDS, note_first_look, note_model_check  # noqa: E402
HAS_MODEL = models.has_model


class Runner:
    def __init__(self, *results): self.results = list(results); self.requests = []
    def __call__(self, request): self.requests.append(request); return {'status': self.results.pop(0)}


def signal(source_id, account='work', hours_ago=2, title='Pricing question'):
    when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours_ago)).isoformat()
    return {'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': when, 'title': title,
            'body': 'Can you confirm?', 'metadata': {'from': 'Sam Example <sam@example.com>'}, 'deleted': False}


class FastFirstLook(unittest.TestCase):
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

    def step(self, runner, minutes=0):
        with self.later(minutes):
            return self.app.review_step(runner)

    def runs(self):
        with self.store.connect() as db: return [dict(r) for r in db.execute('SELECT * FROM review_runs ORDER BY started_at')]

    def finish(self, status='ok', error=None, minutes=0):
        with self.later(minutes), self.store.connect() as db:
            db.execute('UPDATE review_runs SET status=?,error=?,finished_at=? WHERE finished_at IS NULL', (status, error, a.now()))

    def claim(self, run_id):
        """What the review run gets to see, all of it marked reviewed (as a finished review does)."""
        seen = []
        while True:
            claim = self.store.begin_analysis(['work'], 40, a.REVIEW_SESSION_PREFIX + run_id, run_id)
            if not claim.get('analysis_id'):
                return seen
            ids = [e['id'] for e in claim['events']]
            seen += ids
            with self.store.connect() as db:
                db.execute('UPDATE events SET analyzed_version=version WHERE id IN (' + ','.join('?' * len(ids)) + ')', ids)
                db.execute("UPDATE analyses SET status='complete',finished_at=? WHERE id=?", (a.now(), claim['analysis_id']))

    def test_a_quick_look_at_the_newest_mail_starts_with_the_first_page_then_the_full_week_without_repeats(self):
        bootstrap = {'mode': 'bootstrap', 'base_history': '1', 'after': 0}
        self.store.commit_page('work', bootstrap, [], record_sync=False)
        self.assertEqual(self.state()['why'], 'mail')  # not even the first page yet
        self.store.commit_page('work', {**bootstrap, 'page_token': 'p2'}, [signal(f'new{n}') for n in range(30)])
        self.assertEqual(self.state(), {'state': 'due', 'quick': True, 'waiting': a.QUICK_LOOK_SIGNALS, 'total': 30, 'batch': a.QUICK_LOOK_SIGNALS, 'hours': 168, 'days': 7, 'unit': 'email'})
        self.assertEqual(self.step(Runner('admitted')), 'admitted')  # at once: no waiting for the rest of the mail
        run = self.runs()[0]
        self.assertEqual((run['preview'], run['auto'], run['window_hours'], run['budget'], run['planned']), (1, 1, 168, 20, 20))
        quick = self.claim(run['run_id'])
        self.assertEqual(len(quick), a.QUICK_LOOK_SIGNALS)  # bounded
        self.assertEqual(self.step(Runner('ok'), 3), 'ok')
        # The rest of the mail, older too, comes in; the first look digs on at once (no to-do yet), without waiting for
        # the rest of the import
        self.store.commit_page('work', {**bootstrap, 'page_token': 'p3'}, [signal(f'old{n}', hours_ago=24 * 4) for n in range(10)])
        self.assertEqual(self.state(4), {'state': 'due', 'waiting': 20, 'total': 20, 'batch': 20, 'days': 7, 'unit': 'email'})
        self.assertEqual(self.step(Runner('admitted'), 5), 'admitted')
        full = self.runs()[1]
        # Then the most promising of the week, a batch at a time
        self.assertEqual((full['window_hours'], full['budget'], full['promising']), (None, a.FIRST_LOOK_NEXT_SIGNALS, 1))
        rest = self.claim(full['run_id'])
        self.assertEqual(len(rest), 20)
        self.assertFalse(set(quick) & set(rest))  # nothing reviewed twice, so no card twice
        self.assertEqual(self.step(Runner('ok'), 9), 'ok')
        self.assertEqual(self.state(10)['why'], 'mail')  # nothing left, but a mailbox still importing may bring more
        self.store.commit_page('work', {'mode': 'incremental', 'history_id': '2', 'after': 0, 'backfilled_at': a.now()}, [])
        self.assertIsNone(self.state(10))  # the week looked through: done
        with self.store.connect() as db:
            self.assertEqual(a.first_cards_report(db, self.app.config['accounts'])['dig'], 'covered')

    def test_the_empty_state_and_the_setup_page_say_the_same_time_to_the_first_to_dos(self):
        # The dashboard said "Haven't snooped around yet." with Check now while the first review was on its way by
        # itself. review_live now carries about when the first to-dos come, at the setup page's own pace.
        current = dt.datetime(2026, 11, 7, 10, 0, tzinfo=dt.timezone.utc)
        eta = lambda *args, **kw: a.first_eta_minutes(*args, current=current, **kw)
        self.assertEqual(eta({'planned': 20, 'done': 5}, None, None), 1)
        self.assertEqual(eta(None, {'state': 'due', 'waiting': 20}, None), 1)
        self.assertIsNone(eta(None, {'state': 'waiting', 'why': 'model'}, None))  # waits on the owner: no time to say
        queue = {'first': True, 'planned': 55, 'starts_at': (current + dt.timedelta(minutes=2)).isoformat()}
        self.assertEqual(eta(None, None, queue), 13)  # ordinary queue when there's no first look
        self.assertIsNone(eta(None, None, {**queue, 'first': False}))  # not the first review: not for someone new
        self.assertIsNone(eta(None, None, None))
        # It counts down while the batch reads: the done count only moves when a batch saves
        started = lambda seconds: (current - dt.timedelta(seconds=seconds)).isoformat()
        self.assertEqual(eta({'planned': 20, 'done': 0, 'started_at': started(0)}, None, None, batch_seconds=240), 4)
        self.assertEqual(eta({'planned': 20, 'done': 0, 'started_at': started(90)}, None, None, batch_seconds=240), 3)
        self.assertEqual(eta({'planned': 20, 'done': 0, 'started_at': started(200)}, None, None, batch_seconds=240), 1)
        self.assertEqual(eta({'planned': 20, 'done': 0, 'started_at': started(900)}, None, None, batch_seconds=240), 1)  # late: about a minute, never 0
        self.assertEqual(eta({'planned': 20, 'done': 0, 'started_at': 'not a time'}, None, None, batch_seconds=240), 4)
        self.store.commit_page('work', {}, [signal('m1')])
        self.app.config['review_worker'] = {'enabled': True}
        live = self.app.review_live()
        self.assertEqual(live['cards']['count'], 0)
        self.assertIn('first_eta', live)

    def test_after_a_quick_look_that_left_nothing_the_first_look_is_done(self):
        self.store.commit_page('work', {}, [signal('m1')])
        self.step(Runner('admitted'))
        self.claim(self.runs()[0]['run_id'])
        self.finish()
        self.assertIsNone(self.state(1))

    def test_failed_tries_come_back_within_minutes_doubling_and_a_rate_limit_waits_longer(self):
        self.store.commit_page('work', {}, [signal('m1')])
        self.step(Runner('admitted'))
        self.finish('error', 'runtime_error')
        self.assertEqual(self.state(1)['why'], 'retry')
        self.assertEqual(self.state(3)['state'], 'due')  # 2 minutes after the first failure
        self.step(Runner('admitted'), 3)
        self.finish('error', 'runtime_error', minutes=3)
        self.assertEqual(self.state(6)['why'], 'retry')
        self.assertEqual(self.state(8)['state'], 'due')  # then 4
        self.step(Runner('admitted'), 8)
        self.finish('error', 'rate_limited', minutes=8)
        # Three quick tries: the full look takes over, and after a rate limit it waits the long wait
        look = self.state(20)
        self.assertEqual((look.get('quick'), look['why']), (None, 'retry'))
        self.assertEqual(self.state(40)['state'], 'due')

    def test_the_report_has_timestamps_counts_and_codes_only(self):
        accounts = self.app.config['accounts']
        with self.store.connect() as db:
            self.assertEqual(a.first_cards_report(db, accounts)['sources'], [{'service': 'gmail', 'first_page_at': None, 'first_import_at': None}])
        bootstrap = {'mode': 'bootstrap', 'base_history': '1', 'after': 0}
        self.store.commit_page('work', bootstrap, [], record_sync=False)
        self.store.commit_page('work', {**bootstrap, 'page_token': 'p2'}, [signal(f'm{n}', title='Secret pricing words') for n in range(3)])
        with self.later(0):
            self.step(Runner('admitted'))
        with self.store.connect() as db:
            report = a.first_cards_report(db, accounts)
        self.assertEqual((report['look']['state'], report['look']['quick'], report['look']['planned']), ('running', True, 3))
        self.assertEqual(report['eta_minutes'], 1)
        self.store.commit_page('work', {'mode': 'incremental', 'history_id': '2', 'after': 0, 'backfilled_at': a.now()}, [])
        card = self.store.suggest('pricing', 'Reply to Sam about pricing', 'Sam asked.', [1])
        self.store.note_card_shown()
        self.finish('ok', minutes=1)
        self.store.decide(card['id'], 'reject', 'Not useful', 'd1', 'dashboard')
        with self.store.connect() as db:
            report = a.first_cards_report(db, accounts)
        source = report['sources'][0]
        self.assertTrue(source['first_page_at'] and source['first_import_at'])
        self.assertEqual((report['quick']['status'], report['quick']['cards'], report['quick']['tries']), ('ok', 1, 1))
        self.assertNotIn('full', report)
        self.assertEqual((report['cards'], report['first_action']), (1, 'dismiss'))
        self.assertTrue(report['first_card_at'] and report['first_card_shown_at'] and report['first_action_at'])
        self.assertEqual((report['first_approved_at'], report['first_approved']), (None, None))  # Not needed is no approval
        second = self.store.suggest('contract', 'Send Sam the contract', 'Sam asked.', [2])
        self.store.decide(second['id'], 'complete', '', 'd2', 'dashboard')
        with self.store.connect() as db:
            report = a.first_cards_report(db, accounts)
        self.assertEqual((report['first_action'], report['first_approved']), ('dismiss', 'done'))
        self.assertTrue(report['first_approved_at'] >= report['first_action_at'])
        self.assertNotIn('eta_minutes', report)  # cards are there
        text = json.dumps(report)
        for secret in ('Secret', 'pricing', 'Sam', 'example.com', 'work'):
            self.assertNotIn(secret, text)

    def test_the_first_useful_to_do_is_the_first_approved_one_from_someones_message(self):
        self.store.commit_page('work', {}, [dict(signal('f1'), kind='machine.fault'), signal('m1'), signal('m2'),
                                            dict(signal('r1'), kind=USEFUL_OWN_KINDS[0])])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        own = self.store.suggest('fault', 'Mail stopped syncing', 'The Machine saw it.', [ids['f1']])
        routine = self.store.suggest('routine', 'Weekly update draft', 'Drafted.', [ids['r1']])
        skipped = self.store.suggest('first', 'Reply to Sam', 'Sam asked.', [ids['m1']])
        useful = self.store.suggest('second', 'Send Sam the contract', 'Sam asked.', [ids['m2']])
        with self.store.connect() as db:
            for card, at in ((own, '01'), (routine, '02'), (skipped, '03'), (useful, '04')):
                db.execute('UPDATE suggestions SET created_at=? WHERE id=?', (f'2099-01-01T00:{at}:00+00:00', card['id']))
        for n, card in enumerate((own, routine)):
            self.store.decide(card['id'], 'accept', '', f'o{n}', 'dashboard')
        self.store.decide(skipped['id'], 'reject', 'Not useful', 'd1', 'dashboard')
        with self.store.connect() as db:
            self.assertIsNone(a.first_cards_report(db, [])['first_useful_at'])  # The Machine's own and Not needed don't count
        self.store.decide(useful['id'], 'complete', '', 'd2', 'dashboard')
        with self.store.connect() as db:
            self.assertEqual(a.first_cards_report(db, [])['first_useful_at'], '2099-01-01T00:04:00+00:00')
        self.assertEqual(USEFUL_OWN_KINDS, MACHINE_OWN)

    def test_an_install_with_cards_from_before_keeps_no_first_card_milestones(self):
        self.store.commit_page('work', {}, [signal('m1', hours_ago=24 * 30)])
        card = self.store.suggest('old', 'Reply to Sam', 'Sam asked.', [1])
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET created_at='2026-01-01T00:00:00+00:00'")
            db.execute("UPDATE milestones SET at='2026-10-01T00:00:00+00:00' WHERE name='tracking_since'")
        self.store.note_card_shown()
        self.store.decide(card['id'], 'complete', '', 'd1', 'dashboard')
        with self.store.connect() as db:
            db.execute("UPDATE decisions SET created_at='2026-02-01T00:00:00+00:00'")
            report = a.first_cards_report(db, [])
        self.assertEqual((report['first_card_at'], report['first_card_shown_at'], report['first_action']), (None, None, None))
        # A source past its first import before this was recorded keeps none either
        other = a.Store(Path(self.temp.name) / 'second.sqlite')
        other.commit_page('home', {'mode': 'incremental'}, [], record_sync=False)
        other.commit_page('home', {'mode': 'incremental', 'history_id': '3'}, [])
        with other.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM milestones WHERE name LIKE 'first_%'").fetchone())


    def test_once_reviews_are_on_the_first_review_is_a_quick_one_at_once_then_the_rest(self):
        self.app.config.update(review_worker={'enabled': True}, delivery_enabled=True)
        bootstrap = {'mode': 'bootstrap', 'base_history': '1', 'after': 0}
        self.store.commit_page('work', bootstrap, [signal(f'new{n}') for n in range(25)] + [signal(f'old{n}', hours_ago=24 * 4) for n in range(5)])
        self.assertEqual(self.step(Runner('admitted')), 'admitted')  # mail still coming in, only 30 signals: still at once
        run = self.runs()[0]
        self.assertEqual((run['preview'], run['auto'], run['window_hours'], run['budget'], run['planned']), (0, 1, 168, 20, 20))
        quick = self.claim(run['run_id'])
        self.assertEqual(len(quick), 20)
        with self.store.connect() as db:
            # the newest, led by the one who has waited longest (its draft is ready on arrival): one old signal, no more
            self.assertEqual(len({e for (e,) in db.execute("SELECT id FROM events WHERE source_id LIKE 'old%'")} & set(quick)), 1)
        self.assertEqual(self.step(Runner('ok'), 2), 'ok')
        with self.store.connect() as db:
            report = a.first_cards_report(db, self.app.config['accounts'])
            self.assertEqual((report['quick']['status'], report['quick']['planned']), ('ok', 20))
        self.store.commit_page('work', {'mode': 'incremental', 'history_id': '2', 'after': 0, 'backfilled_at': a.now()}, [])
        self.assertEqual(self.step(Runner('admitted'), 4), 'admitted')  # the rest follows right away, as a regular review
        rest = self.runs()[1]
        self.assertEqual((rest['window_hours'], rest['budget'], rest['promising']), (None, a.FIRST_LOOK_NEXT_SIGNALS, 1))
        self.assertFalse(set(quick) & set(self.claim(rest['run_id'])))
        self.assertEqual(self.step(Runner('ok'), 6), 'ok')
        with self.store.connect() as db:
            report = a.first_cards_report(db, self.app.config['accounts'])
            self.assertEqual(report['full']['status'], 'ok')
            self.assertEqual(self.app.quick_first_review(db), 0)  # once

    def test_once_reviews_are_on_the_quick_review_waits_for_the_ais_check_then_starts_at_once(self):
        # The hosted setup turned reviews on seconds after a Claude sign-in; the quick review started before the new
        # sign-in answered its check (model_check.py), its one call failed and the first look failed with it (2026-12-13)
        self.app.config.update(review_worker={'enabled': True}, delivery_enabled=True)
        self.store.commit_page('work', {'mode': 'bootstrap', 'base_history': '1', 'after': 0}, [signal(f'new{n}') for n in range(25)])
        checked = []
        gate = lambda config=None, wait=True, answered=None, unknown=True: answered is None or bool(checked)
        with patch_everywhere(a, 'has_model', side_effect=gate):
            self.assertIsNone(self.step(Runner()))  # signed in, not checked yet: no run, nothing failed
            self.assertEqual(self.runs(), [])
            checked.append(True)  # the check answered
            self.assertEqual(self.step(Runner('admitted')), 'admitted')  # at once, no back-off
        run = self.runs()[0]
        self.assertEqual((run['window_hours'], run['planned']), (168, 20))

    def test_once_reviews_are_on_the_first_looks_last_state_leaves_the_report(self):
        # A first look noted "due" with reviews off, then reviews went on (2026-10-27): the report kept "due" and
        # "first to-dos in about 4 min" for hours, with nothing left to review
        with self.store.connect() as db:
            self.store.note_first_look(db, {'state': 'due', 'quick': True, 'waiting': 14})
            report = a.first_cards_report(db, self.app.config['accounts'])
        self.assertEqual((report['look']['state'], report['eta_minutes']), ('due', 1))
        self.app.config.update(review_worker={'enabled': True}, delivery_enabled=True)
        self.assertIsNone(self.step(Runner()))  # nothing waiting
        with self.store.connect() as db:
            report = a.first_cards_report(db, self.app.config['accounts'])
        self.assertNotIn('look', report)
        self.assertNotIn('eta_minutes', report)

    def test_an_install_that_reviewed_before_gets_no_quick_review(self):
        self.app.config.update(review_worker={'enabled': True}, delivery_enabled=True)
        with self.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES('r0','ok',?,?,?)", ('2026-01-01T00:00:00+00:00',) * 3)
        self.store.commit_page('work', {}, [signal(f'm{n}') for n in range(5)])
        with self.store.connect() as db:
            self.assertEqual(self.app.quick_first_review(db), 0)
        self.step(Runner('admitted'))
        self.assertTrue(all(r['window_hours'] is None for r in self.runs()))

    def mail(self, source_id, sender, to='me@example.com', labels=(), hours_ago=2, thread=None):
        when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours_ago)).isoformat()
        return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': when, 'title': 'Hello',
                'body': 'Text', 'metadata': {'from': sender, 'to': to, 'labels': list(labels), 'thread_id': thread or source_id}, 'deleted': False}

    def test_the_quick_look_takes_what_most_likely_needs_the_owner_first(self):
        a.Store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'me@example.com'}]
        self.addCleanup(setattr, a.Store, 'accounts', [])
        newsletters = [self.mail(f'news{n}', 'Shop <news@shop.example>', labels=['CATEGORY_PROMOTIONS'], hours_ago=1) for n in range(25)]
        robots = [self.mail(f'robot{n}', 'noreply@service.example', hours_ago=1) for n in range(5)]
        crowd = [self.mail('crowd', 'Ann <ann@example.org>', to='a@x.example, b@x.example, c@x.example, me@example.com', hours_ago=1)]
        asked = [self.mail(f'ask{n}', f'Person {n} <p{n}@example.org>', hours_ago=30 + n) for n in range(3)]
        answered = [self.mail('answered', 'Bo <bo@example.org>', hours_ago=20, thread='t-bo'),
                    self.mail('reply', 'me@example.com', to='bo@example.org', labels=['SENT'], hours_ago=19, thread='t-bo')]
        self.store.commit_page('work', {}, newsletters + robots + crowd + asked + answered)
        self.step(Runner('admitted'))
        run = self.runs()[0]
        claim = self.store.begin_analysis(['work'], 40, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
        with self.store.connect() as db:
            names = {i: s for i, s in db.execute('SELECT id,source_id FROM events')}
        order = [names[e['id']] for e in claim['events']]
        self.assertEqual(len(order), a.QUICK_LOOK_SIGNALS)
        # People asking the owner, unanswered, the longest waiting first, then newest first; then the rest, the owner's
        # own sent mail and automated mail last: sent mail never fills the quick look ahead of what others sent
        self.assertEqual(order[:3], ['ask2', 'ask0', 'ask1'])
        self.assertEqual(order[3:5], ['crowd', 'answered'])  # one of many on it, or answered since
        self.assertTrue(all(x.startswith(('news', 'robot')) for x in order[5:]))
        self.assertNotIn('reply', order)

    def test_mail_to_the_owners_alias_counts_as_to_them_and_their_sent_mail_comes_after_it(self):
        # 2026-11-04: mail to a send-as alias ranked as "one of many on it", behind the owner's own sent mail, so the
        # quick look read their sent mail and calendar and none of the people writing to the alias
        a.Store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'me@example.com'}]
        self.addCleanup(setattr, a.Store, 'accounts', [])
        with self.store.connect() as db:
            a.own_addresses.save_fetched(db, 'work', [{'address': 'me@example.com', 'primary': True, 'alias': True, 'verified': True},
                                                      {'address': 'me@alias.example', 'primary': False, 'alias': True, 'verified': True}], a.now())
        sent = [self.mail(f'sent{n}', 'Me <me@alias.example>', to=f'p{n}@example.org', labels=['SENT'], hours_ago=1) for n in range(30)]
        people = [self.mail(f'ask{n}', f'Person {n} <p{n}@example.net>', to='Me <me@alias.example>', hours_ago=5 + n) for n in range(4)]
        self.store.commit_page('work', {}, sent + people)
        self.step(Runner('admitted'))
        run = self.runs()[0]
        claim = self.store.begin_analysis(['work'], 40, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
        with self.store.connect() as db:
            names = {i: s for i, s in db.execute('SELECT id,source_id FROM events')}
        order = [names[e['id']] for e in claim['events']]
        self.assertEqual(sorted(order[:4]), ['ask0', 'ask1', 'ask2', 'ask3'])
        self.assertTrue(all(x.startswith('sent') for x in order[4:]))

    def test_upcoming_events_and_a_burst_of_newsletters_never_crowd_out_who_waits(self):
        a.Store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'me@example.com'}]
        self.addCleanup(setattr, a.Store, 'accounts', [])
        news = [self.mail(f'news{n}', 'Shop <news@shop.example>', labels=['CATEGORY_PROMOTIONS'], hours_ago=1) for n in range(600)]
        soon = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=3)).isoformat()
        upcoming = [{'account_id': 'work', 'source_id': f'event{n}', 'kind': 'calendar.event', 'occurred_at': soon, 'title': 'Sync',
                     'body': 'Meeting', 'metadata': {}, 'deleted': False} for n in range(600)]
        self.store.commit_page('work', {}, news + upcoming + [self.mail('ask', 'Sam <sam@example.org>', hours_ago=40)])
        self.step(Runner('admitted'))
        run = self.runs()[0]
        claim = self.store.begin_analysis(['work'], 40, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
        with self.store.connect() as db:
            names = {i: s for i, s in db.execute('SELECT id,source_id FROM events')}
        self.assertEqual(names[claim['events'][0]['id']], 'ask')

    def test_a_slack_dm_from_a_person_counts_like_any_direct_message(self):
        a.Store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'me@example.com'}]
        self.addCleanup(setattr, a.Store, 'accounts', [])
        when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=1)).isoformat()
        slack = lambda sid, kind: {'account_id': 'work', 'source_id': sid, 'kind': 'slack.message', 'occurred_at': when, 'title': 'Slack',
                                   'body': 'Can you check this?', 'metadata': {'channel_id': 'C' + sid, 'conversation_type': kind, 'user_id': 'U2'},
                                   'deleted': False}
        self.store.commit_page('work', {}, [slack('channel', 'channel'), self.mail('mine', 'me@example.com', to='kim@example.org',
                                                                                  labels=['SENT'], hours_ago=2), slack('dm', 'dm')])
        self.step(Runner('admitted'))
        run = self.runs()[0]
        claim = self.store.begin_analysis(['work'], 40, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
        with self.store.connect() as db:
            names = {i: s for i, s in db.execute('SELECT id,source_id FROM events')}
        self.assertEqual([names[e['id']] for e in claim['events']], ['dm', 'channel', 'mine'])

    def test_of_the_upcoming_appointments_the_soonest_come_first(self):
        a.Store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'me@example.com'}]
        self.addCleanup(setattr, a.Store, 'accounts', [])
        at = lambda days: (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=days)).isoformat()
        events = [{'account_id': 'work', 'source_id': f'in{d}', 'kind': 'calendar.event', 'occurred_at': at(d), 'title': 'Sync',
                   'body': 'Meeting', 'metadata': {}, 'deleted': False} for d in (30, 1, 9)]
        self.store.commit_page('work', {}, events + [self.mail('ask', 'Sam <sam@example.org>', hours_ago=3)])
        self.step(Runner('admitted'))
        run = self.runs()[0]
        claim = self.store.begin_analysis(['work'], 40, a.REVIEW_SESSION_PREFIX + run['run_id'], run['run_id'])
        with self.store.connect() as db:
            names = {i: s for i, s in db.execute('SELECT id,source_id FROM events')}
        self.assertEqual([names[e['id']] for e in claim['events']], ['ask', 'in1', 'in9', 'in30'])

    def test_first_look_cards_that_want_a_draft_get_one_once_reviews_are_on(self):
        self.store.commit_page('work', {}, [signal('m1'), signal('m2'), signal('m3')])
        self.step(Runner('admitted'))
        wanted = self.store.suggest('a', 'Reply to Sam about pricing', 'Sam asked.', [1], ahead=True)
        plain = self.store.suggest('b', 'Note the new office hours', 'FYI.', [2])
        touched = self.store.suggest('c', 'Answer Kim', 'Kim asked.', [3], ahead=True)
        self.assertEqual((wanted['status'], wanted.get('preview')), ('pending', True))  # a preview: nothing prepared yet
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM preparations').fetchone())
        self.store.decide(touched['id'], 'reject', 'No', 'd1', 'dashboard')
        self.step(Runner('ok'), 2)
        self.app.config.update(review_worker={'enabled': True}, delivery_enabled=True)  # reviews turn on
        with patch.object(self.app, 'quick_first_review', return_value=0):
            self.step(Runner('admitted'), 3)
        with self.store.connect() as db:
            prepared = {r[0] for r in db.execute('SELECT suggestion_id FROM preparations')}
            status = dict(db.execute('SELECT id,status FROM suggestions'))
            self.assertEqual(db.execute("SELECT status FROM deliveries WHERE suggestion_id=?", (wanted['id'],)).fetchone()[0], 'previewed')  # still never sent
            self.assertIsNone(db.execute('SELECT 1 FROM first_look_ahead').fetchone())  # once
        self.assertEqual(prepared, {wanted['id']})
        self.assertEqual((status[wanted['id']], status[plain['id']], status[touched['id']]), ('accepted', 'pending', 'rejected'))

    def test_an_owner_preview_prepares_nothing_later(self):
        self.store.commit_page('work', {}, [signal('m1')])
        self.app.start_preview()  # the owner's own, not the first look
        self.store.suggest('a', 'Reply to Sam about pricing', 'Sam asked.', [1], ahead=True)
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM first_look_ahead').fetchone())

    def test_review_live_names_the_newest_card(self):
        self.assertEqual(self.app.review_live()['cards'], {'count': 0, 'newest': None})
        self.store.commit_page('work', {}, [signal('m1')])
        card = self.store.suggest('a', 'Reply to Sam', 'Sam asked.', [1])
        with self.store.connect() as db:
            created = db.execute('SELECT created_at FROM suggestions WHERE id=?', (card['id'],)).fetchone()[0]
        self.assertEqual(self.app.review_live()['cards'], {'count': 1, 'newest': created})

    def test_first_look_phases_stay_reported_with_reviews_already_on(self):
        # Hosted setup turns reviews on right after install while the Gateway starts and before the AI's check passes
        # (2026-12-15: review_live dropped first_look to None and the dashboard fell back to "Nosing through 87 new messages").
        self.app.config.update(review_worker={'enabled': True}, delivery_enabled=True)
        self.store.commit_page('work', {'mode': 'bootstrap', 'base_history': '1', 'after': 0}, [], record_sync=False)
        ready = {'state': None}  # None: Gateway starting / models status unread; True: ready; False: signed out
        with patch_everywhere(a, 'main_model', return_value='openai/gpt-test'), \
                patch_everywhere(a, 'model_ready', side_effect=lambda config=None, wait=True, **k: ready['state']) as mr, \
                patch_everywhere(a, 'has_model', side_effect=HAS_MODEL):
            # Gateway starting, before the first page of mail: still reported, total 0 until known
            live = self.app.review_live()
            self.assertEqual((live['first_look']['state'], live['first_look']['why'], live['first_look'].get('starting')),
                             ('waiting', 'model', True))
            self.assertEqual((live['first_look']['total'], live['first_look']['batch'], live['first_look']['unit']), (0, 0, 'email'))
            self.assertEqual(live['first_eta'], 3)
            self.assertTrue(mr.call_args_list)
            self.assertTrue(all(call.kwargs.get('wait') is None for call in mr.call_args_list))
            # 87 emails arrive while the Gateway still starts
            self.store.commit_page('work', {'mode': 'incremental', 'history_id': '2', 'after': 0, 'backfilled_at': a.now()},
                                   [signal(f'm{n}', hours_ago=n + 1) for n in range(87)])
            live = self.app.review_live()
            self.assertEqual((live['first_look']['why'], live['first_look'].get('starting'), live['first_look']['total'],
                              live['first_look']['batch'], live['first_look']['unit'], live['first_eta']),
                             ('model', True, 87, a.QUICK_LOOK_SIGNALS, 'email', 3))
            # Gateway ready, before the AI's check passed: no run starts, setup report shares the same ETA
            ready['state'] = True
            self.assertIsNone(self.step(Runner()))
            self.assertEqual(self.runs(), [])
            live = self.app.review_live()
            self.assertEqual((live['first_look']['why'], 'error' in live['first_look'], live['first_look']['total'],
                              live['first_look']['batch'], live['first_eta']),
                             ('model_check', False, 87, a.QUICK_LOOK_SIGNALS, 2))
            with self.store.connect() as db:
                self.assertEqual(a.first_cards_report(db, self.app.config['accounts'])['eta_minutes'], 2)
            # Failed AI check and usage limit keep their details and omit ETA everywhere
            with self.store.connect() as db:
                note_model_check(db, {'model': 'openai/gpt-test', 'ok': False, 'at': a.now(), 'error': '429 limit', 'limit': 'limit'})
            self.assertIsNone(self.step(Runner()))
            live = self.app.review_live()
            self.assertEqual((live['first_look']['why'], live['first_look']['error'], live['first_look']['limit'], live['first_eta']),
                             ('model_check', '429 limit', 'limit', None))
            with self.store.connect() as db:
                self.assertNotIn('eta_minutes', a.first_cards_report(db, self.app.config['accounts']))
            # AI not connected / signed out: behaves as today (why='model', no starting, no ETA)
            ready['state'] = False
            live = self.app.review_live()
            self.assertEqual((live['first_look']['why'], 'starting' in live['first_look'], live['first_eta']), ('model', False, None))
            # AI check passed, between reviews turning on and the first run
            ready['state'] = True
            with self.store.connect() as db:
                note_model_check(db, {'model': 'openai/gpt-test', 'ok': True, 'at': a.now()})
            live = self.app.review_live()
            self.assertEqual((live['first_look']['state'], live['first_look']['quick'], live['first_look']['waiting'],
                              live['first_look']['total'], live['first_look']['batch'], live['first_eta']),
                             ('due', True, a.QUICK_LOOK_SIGNALS, 87, a.QUICK_LOOK_SIGNALS, 1))
            # First batch running: total stays 87, ETA does not jump up
            self.assertEqual(self.step(Runner('admitted')), 'admitted')
            live = self.app.review_live()
            self.assertIsNone(live['first_look'])
            self.assertEqual((live['first_dig']['read'], live['first_dig']['total'], live['first_dig']['unit'], live['first_eta']),
                             (0, 87, 'email', 1))
            # Between batches (20 saved, 0 to-dos): first_dig stays up
            with self.later(1):
                self.claim(self.runs()[0]['run_id'])
            self.assertEqual(self.step(Runner('ok'), 1), 'ok')
            with self.later(1):
                live = self.app.review_live()
            self.assertEqual(live['runs'], [])
            self.assertEqual((live['first_dig']['read'], live['first_dig']['total']), (20, 87))
            # After the first look ends: nothing reported and no models status read
            with self.store.connect() as db:
                db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) VALUES('first_dig_done',?,'cards')", (a.now(),))
            before_calls = mr.call_count
            live = self.app.review_live()
            self.assertIsNone(live['first_look'])
            self.assertIsNone(live['first_dig'])
            self.assertEqual(mr.call_count, before_calls)

    def test_first_look_off_and_already_reviewed_and_no_models_status_on_reviews_enabled(self):
        self.app.config.update(review_worker={'enabled': True, 'first_look': False}, delivery_enabled=True)
        self.store.commit_page('work', {}, [signal(f'm{n}') for n in range(10)])
        with patch_everywhere(a, 'main_model', return_value='openai/gpt-test'), \
                patch_everywhere(a, 'model_ready', return_value=True) as mr, \
                patch_everywhere(a, 'has_model', side_effect=HAS_MODEL):
            live = self.app.review_live()
            self.assertIsNone(live['first_look'])
            self.assertEqual(mr.call_count, 0)
            self.app.config['review_worker'] = {'enabled': True}
            with self.store.connect() as db:
                db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES('r0','ok',?,?,?)",
                           ('2026-01-01T00:00:00+00:00',) * 3)
            live = self.app.review_live()
            self.assertIsNone(live['first_look'])
            self.assertEqual(mr.call_count, 0)

    def test_first_eta_uses_quick_size_and_this_machines_finished_batches(self):
        current = dt.datetime(2026, 12, 15, 20, 0, tzinfo=dt.timezone.utc)
        at = lambda seconds: (current + dt.timedelta(seconds=seconds)).isoformat()
        eta = lambda *args, **kw: a.first_eta_minutes(*args, current=current, **kw)
        # 87 waiting messages: uses quick batch size (20) and realistic batch time, not 87 * 12 s (18 min)
        self.assertEqual(eta(None, None, {'first': True, 'planned': 87, 'starts_at': at(0)}), 18)
        self.assertEqual(eta(None, {'state': 'due', 'waiting': 87, 'batch': 20}, {'first': True, 'planned': 87}), 1)
        from machine.app.review import first_batch_seconds
        # Never jumps up across phases or when a run starts
        seq = [
            eta(None, {'state': 'waiting', 'why': 'model', 'starting': True, 'waiting': 87, 'batch': 20}, None),
            eta(None, {'state': 'waiting', 'why': 'model_check', 'waiting': 87, 'batch': 20}, None),
            eta(None, {'state': 'due', 'quick': True, 'waiting': 20, 'batch': 20}, None),
            eta({'planned': 20, 'done': 0, 'started_at': at(0)}, None, None),
        ]
        self.assertEqual(seq, [3, 2, 1, 1])
        self.assertTrue(all(x >= y for x, y in zip(seq, seq[1:])))
        # Counts down from retry_at and from started_at
        self.assertEqual(eta(None, {'state': 'waiting', 'why': 'retry', 'waiting': 20, 'retry_at': at(180)}, None), 4)
        self.assertEqual(eta(None, {'state': 'waiting', 'why': 'retry', 'waiting': 20, 'retry_at': at(60)}, None), 2)
        self.assertEqual(eta({'planned': 20, 'done': 0, 'started_at': at(0)}, None, None, batch_seconds=180), 3)
        self.assertEqual(eta({'planned': 20, 'done': 0, 'started_at': at(-70)}, None, None, batch_seconds=180), 2)
        self.assertEqual(eta({'planned': 20, 'done': 0, 'started_at': at(-130)}, None, None, batch_seconds=180), 1)
        # Failed model check and disconnected model omit ETA
        self.assertIsNone(eta(None, {'state': 'waiting', 'why': 'model_check', 'error': '401', 'waiting': 87}, None))
        self.assertIsNone(eta(None, {'state': 'waiting', 'why': 'model_check', 'failed': True, 'waiting': 87}, None))
        self.assertIsNone(eta(None, {'state': 'waiting', 'why': 'model', 'waiting': 87}, None))
        # Measured from this Machine's own finished batches (live 2026-12-15: 20 took 30 s, 40 took 34 s -> 32 s)
        with self.store.connect() as db:
            checking = {'state': 'waiting', 'why': 'model_check', 'waiting': 25, 'batch': 20}
            with patch_everywhere(a, 'now', return_value=at(-20)):
                note_first_look(db, checking)
            with patch_everywhere(a, 'now', return_value=at(0)):
                note_first_look(db, {**checking, 'waiting': 87})
            self.assertEqual(eta(look={**checking, 'waiting': 87}, db=db), 1)
            self.assertEqual(a.first_cards_report(db, self.app.config['accounts'], current)['eta_minutes'], 1)
            self.assertIsNone(first_batch_seconds(db))
            for rid, start_s, end_s in (('b1', -100, -70), ('b2', -60, -26)):
                db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,planned) VALUES(?,'ok',?,?,?,20)",
                           (rid, at(start_s), at(end_s), at(end_s)))
                db.execute("INSERT INTO analyses(id,started_at,finished_at,items,status,owner_run) VALUES(?,?,?,'[{\"id\":1}]','complete',?)",
                           ('a-' + rid, at(start_s), at(end_s), rid))
            self.assertEqual(first_batch_seconds(db), 32)
            db.execute("DELETE FROM analyses"); db.execute("DELETE FROM review_runs")
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,planned) VALUES('slow','ok',?,?,?,20)",
                       (at(-200), at(-20), at(-20)))
            db.execute("INSERT INTO analyses(id,started_at,finished_at,items,status,owner_run) VALUES('a-slow',?,?,'[{\"id\":1}]','complete','slow')",
                       (at(-200), at(-20)))
            self.assertEqual(first_batch_seconds(db), 180)
        self.assertEqual(eta(None, {'state': 'due', 'waiting': 20}, None, batch_seconds=180), 4)
        self.assertEqual(eta({'planned': 40, 'done': 0, 'started_at': at(0)}, None, None, batch_seconds=180), 3)


if __name__ == '__main__':
    unittest.main()
