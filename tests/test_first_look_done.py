"""The first look's ending (App.first_look_done): once it stopped digging, the dashboard says what it read in counts
(the groups its reviewer sorted the signals into, finish_analysis read) and offers the setup steps that fit. Counts and
codes only, never a message's text. No Gateway, nothing sent: the review is played through the Store."""
import datetime as dt, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import machine.app.first_look as machine_app_first_look
import machine.main as machine_main
import machine.prompts.review as machine_prompts_review
import machine.store.review as machine_store_review
import timeutil
from seams import flag_off  # noqa: E402


def signal(source_id, account='work', kind='gmail.message', days_ago=1):
    when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days_ago)).isoformat()
    return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': when, 'title': 'Your invoice is ready',
            'body': 'Nothing to do.', 'metadata': {'from': 'Billing <no-reply@billing.example>'}, 'deleted': False}


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class FirstLookDone(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'gateway', 'service': 'gateway'}, {'id': 'work', 'service': 'outlook'},
                                        {'id': 'work-cal', 'service': 'outlook_calendar'}], 'review_worker': {'enabled': True}}

    def look(self, signals, read=None, run=None, **columns):
        """One first-look run that claims `signals` and finishes them, sorted as `read` says."""
        self.store.commit_page(signals[0]['account_id'], {}, signals)
        run = run or 'r1'
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM events WHERE analyzed_version<version ORDER BY id')]
            cols = {'preview': 1, 'auto': 1, 'window_hours': 168, **columns}
            db.execute(f"INSERT INTO review_runs(run_id,status,started_at,updated_at,{','.join(cols)}) VALUES(?,'ok',?,?,{','.join('?' * len(cols))})",
                       (run, timeutil.now(), timeutil.now(), *cols.values()))
            items = [{'id': i, 'version': 1, 'page': 0} for i in ids]
            db.execute("INSERT INTO analyses(id,started_at,items,status,owner_session,owner_run) VALUES(?,?,?,'running',?,?)",
                       ('an-' + run, timeutil.now(), json.dumps(items), machine_store_review.REVIEW_SESSION_PREFIX + run, run))
        self.store.finish_analysis('an-' + run, '', machine_store_review.REVIEW_SESSION_PREFIX + run, run, read=read(ids) if callable(read) else read)
        return ids

    def done(self, why='covered', at=None):
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) VALUES('first_dig_done',?,?)", (at or timeutil.now(), why))

    def test_it_says_what_it_read_in_counts_and_the_steps_that_fit(self):
        ids = self.look([signal(f'm{n}') for n in range(8)])
        self.assertIsNone(self.app.first_look_done())  # still digging: no ending yet
        self.done()
        got = self.app.first_look_done()
        self.assertEqual(got['kinds'], {'email': 8})
        self.assertEqual(got['read'], {})  # the reviewer gave no groups: counts by kind only
        self.assertEqual((got['todos'], got['acted'], got['days']), (0, False, 7))
        self.assertEqual(got['next'], ['inbox'])  # a calendar is connected; one mailbox only
        self.assertNotIn('Your invoice', json.dumps(got))  # counts only, never a message's text
        self.assertEqual(len(ids), 8)

    def test_the_reviewers_groups_are_kept_and_counted_and_nonsense_is_left_out(self):
        self.store.commit_page('work', {}, [signal('x0')])  # a signal from outside the batches below
        with self.store.connect() as db:
            outside = db.execute('SELECT id FROM events').fetchone()[0]
            db.execute('UPDATE events SET analyzed_version=version')
        first = self.look([signal(f'm{n}') for n in range(5)] + [signal('meet', kind='outlook_calendar.event')],
                          read={'newsletters': [], 'bogus': [1], 'notifications': 'all'})
        # The dig's next batch, from another mailbox, sorted this time: its groups count, ids from outside the batch don't
        self.app.config['accounts'].append({'id': 'home', 'service': 'gmail'})
        more = self.look([signal(f'h{n}', account='home') for n in range(4)], run='r2', promising=1, window_hours=None, preview=0, auto=0,
                         read=lambda ids: {'people': [ids[0]], 'newsletters': [ids[1], str(ids[2])], 'notifications': [ids[3], outside, 'x'], 'bogus': [ids[0]]})
        with self.store.connect() as db:
            kept = {i['id']: i.get('read') for i in json.loads(db.execute("SELECT items FROM analyses WHERE id='an-r2'").fetchone()[0])}
            self.assertNotIn('read', db.execute("SELECT items FROM analyses WHERE id='an-r1'").fetchone()[0])
        self.assertEqual(kept, {more[0]: 'people', more[1]: 'newsletters', more[2]: 'newsletters', more[3]: 'notifications'})
        self.done()
        got = self.app.first_look_done()
        self.assertEqual(got['kinds'], {'email': 9, 'meeting': 1})
        self.assertEqual(got['read'], {'people': 1, 'newsletters': 2, 'notifications': 1})
        self.assertEqual(got['next'], [])  # a calendar and two mailboxes: nothing to add
        self.assertEqual(len(first), 6)

    def test_it_counts_the_first_looks_to_dos_and_whether_the_owner_acted(self):
        self.look([signal('m0'), signal('m1')])
        with self.store.connect() as db:
            for n in range(2):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES(?,?,?,?,?,?,?)",
                           (f's{n}', f'k{n}', 'Reply', '', '[1]', '["work"]', timeutil.now()))
        self.done('cards')
        got = self.app.first_look_done()
        self.assertEqual((got['todos'], got['acted']), (2, False))
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1','s0','complete','','dashboard',?)", (timeutil.now(),))
        self.assertTrue(self.app.first_look_done()['acted'])

    def test_a_batch_still_reading_as_it_stopped_counts_its_to_dos_too(self):
        # 2026-11-09: it stopped digging at its third to-do while its last batch still read; that batch saved a fourth,
        # and the line said "found 3 to-dos" over a list of 4 (its reads counted, its to-dos not)
        self.look([signal('m0'), signal('m1')])
        stopped = dt.datetime.fromisoformat(timeutil.now())
        with self.store.connect() as db:
            for n in range(3):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES(?,?,?,?,?,?,?)",
                           (f's{n}', f'k{n}', 'Reply', '', '[1]', '["work"]', timeutil.now()))
            db.execute("UPDATE review_runs SET status='running',finished_at=NULL WHERE run_id='r1'")
        self.done('cards', stopped.isoformat())
        later = stopped + dt.timedelta(seconds=40)
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('s3','k3','Reply','','[1]','[\"work\"]',?)",
                       (later.isoformat(),))
        self.assertEqual(self.app.first_look_done(later + dt.timedelta(seconds=5))['todos'], 4)
        with self.store.connect() as db:  # it ended: what came after it is not the first look's
            db.execute("UPDATE review_runs SET status='ok',finished_at=? WHERE run_id='r1'", ((later + dt.timedelta(seconds=10)).isoformat(),))
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('s4','k4','Reply','','[1]','[\"work\"]',?)",
                       ((later + dt.timedelta(minutes=5)).isoformat(),))
        self.assertEqual(self.app.first_look_done(later + dt.timedelta(minutes=6))['todos'], 4)

    def test_not_after_a_day_not_after_one_that_expired_and_not_without_a_first_look(self):
        self.done()
        self.assertIsNone(self.app.first_look_done())  # no first-look run: an install that reviewed before
        self.look([signal('m0')])
        self.assertIsNone(self.app.first_look_done())  # a review after it stopped digging is not the first look
        self.done()
        self.assertIsNotNone(self.app.first_look_done())
        later = dt.datetime.fromisoformat(timeutil.now()) + dt.timedelta(hours=machine_app_first_look.FIRST_LOOK_DONE_HOURS, minutes=1)
        self.assertIsNotNone(self.app.first_look_done(later))  # never a to-do: it stays a week
        self.assertIsNone(self.app.first_look_done(later + dt.timedelta(days=machine_app_first_look.FIRST_LOOK_EMPTY_DAYS - 1)))
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('s1','k1','Reply','','[1]','[\"work\"]',?)", (later.isoformat(),))
        self.assertIsNone(self.app.first_look_done(later))
        self.done('expired')
        self.assertIsNone(self.app.first_look_done())

    def test_without_a_to_do_it_counts_what_was_read_since(self):
        self.look([signal('m0'), signal('m1')], read=lambda ids: {'people': ids})
        ended = dt.datetime.fromisoformat(timeutil.now())
        self.done(at=ended.isoformat())
        self.look([signal('m2'), signal('m3'), signal('m4')], run='r2', window_hours=None, preview=0, auto=0)
        with self.store.connect() as db:
            db.execute("UPDATE analyses SET finished_at=? WHERE id='an-r2'", ((ended + dt.timedelta(hours=5)).isoformat(),))
            db.execute("UPDATE review_runs SET started_at=? WHERE run_id='r2'", ((ended + dt.timedelta(hours=5)).isoformat(),))
        day = self.app.first_look_done(ended + dt.timedelta(hours=6))
        self.assertEqual((day['kinds'], day['read'], day.get('since')), ({'email': 2}, {'people': 2}, None))
        later = self.app.first_look_done(ended + dt.timedelta(hours=30))
        self.assertEqual((later['kinds'], later['read'], later['todos']), ({'email': 5}, {}, 0))
        self.assertTrue(later['since'])
        self.assertNotIn('month', later)
        with self.store.connect() as db:  # the look back ran: its older mails are said apart, never in the count
            db.execute("INSERT INTO milestones(name,at,detail) SELECT 'look_back',?,json_object('ids',json_array(id)) FROM events WHERE source_id='m4'", (ended.isoformat(),))
        later = self.app.first_look_done(ended + dt.timedelta(hours=30))
        self.assertEqual((later['kinds'], later['month']), ({'email': 4}, True))

    def test_no_mail_or_calendar_means_both_steps(self):
        self.app.config['accounts'] = [{'id': 'work-slack', 'service': 'slack'}]
        self.look([signal('c0', account='work-slack', kind='slack.message')])
        self.done()
        got = self.app.first_look_done()
        self.assertEqual(got['kinds'], {'message': 1})
        self.assertEqual(got['next'], ['calendar'])

    def test_only_the_first_looks_reviews_are_asked_to_sort_what_they_read(self):
        self.look([signal('m0')])
        self.assertTrue(self.store.first_look_run('r1'))
        with self.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at) VALUES('regular','ok',?,?)", (timeutil.now(), timeutil.now()))
        self.assertFalse(self.store.first_look_run('regular'))
        self.done()
        self.assertFalse(self.store.first_look_run('r1'))  # once it stopped digging, no more
        self.assertIn('finish_analysis also add read', machine_prompts_review.review_prompt('r1', ['work'], first_look=True))
        self.assertIn('Never make a to-do to have something to show', machine_prompts_review.review_prompt('r1', ['work'], first_look=True))
        self.assertNotIn('also add read', machine_prompts_review.review_prompt('r1', ['work']))

    def test_signal_families(self):
        self.assertEqual([machine_app_first_look.signal_family(k) for k in ('gmail.message', 'outlook.message', 'calendar.event', 'outlook_calendar.event', 'zoom.transcript',
                                                        'slack.message', 'stripe.event', 'android.notification')],
                         ['email', 'email', 'meeting', 'meeting', 'meeting', 'message', 'other', 'other'])


    # With no to-dos, or one, the ending offers something concrete: a service that mails the owner often and isn't
    # connected (push.mailing_sources, the setup hints' own count), on a self-hosted Machine too.

    def test_a_service_that_mails_often_is_offered_when_it_found_nothing(self):
        slack = [dict(signal(f's{n}'), metadata={'from': 'Slack <notification@slack.com>'}) for n in range(3)]
        self.look([signal('m0')] + slack)
        self.done()
        self.assertEqual(self.app.first_look_done()['connect'], [{'service': 'slack', 'label': 'Slack'}])
        self.app.config['accounts'].append({'id': 'slack', 'service': 'slack'})
        self.assertEqual(self.app.first_look_done()['connect'], [])  # connected just now: gone at once

    def test_nothing_to_offer_with_to_dos_or_too_few_mails(self):
        self.look([signal('m0'), dict(signal('s0'), metadata={'from': 'GitHub <noreply@github.com>'})])
        self.done()
        self.assertEqual(self.app.first_look_done()['connect'], [])  # one mail from GitHub: not worth it yet
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('s0','k0','Reply','','[1]','[\"work\"]',?)", (timeutil.now(),))
        self.assertEqual(self.app.first_look_done()['connect'], [])

    def test_one_to_do_still_offers_a_service_that_mails_often_and_two_do_not(self):
        slack = [dict(signal(f's{n}'), metadata={'from': 'Slack <notification@slack.com>'}) for n in range(3)]
        self.look([signal('m0')] + slack)
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('t0','k0','Reply','','[1]','[\"work\"]',?)", (timeutil.now(),))
        self.done()
        got = self.app.first_look_done()
        self.assertEqual((got['todos'], got['connect']), (1, [{'service': 'slack', 'label': 'Slack'}]))
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('t1','k1','Reply','','[1]','[\"work\"]',?)", (timeutil.now(),))
        self.done()
        got = self.app.first_look_done()
        self.assertEqual((got['todos'], got['connect']), (2, []))


if __name__ == '__main__':
    unittest.main()
