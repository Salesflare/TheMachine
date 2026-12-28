"""Card quality (hit rate), follow-ups on other people's promises, and checks before a result is saved."""
import json
import re
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('quality_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
from machine.store import decisions as store_decisions, todo_moves  # noqa: E402


def mail(source_id, at, sender='Sam <sam@example.com>', thread='t1', labels=('INBOX',), title='Contract'):
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at, 'title': title,
            'body': 'I will send the contract by Friday.', 'deleted': False,
            'metadata': {'from': sender, 'thread_id': thread, 'labels': list(labels)}}


class Base(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App)
        self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'work', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com', 'boundary': 'work:Example'}]}

    def q(self, sql, *args):
        with self.store.connect() as db:
            return dict(db.execute(sql, args).fetchone())

    def deliver(self, sent):
        class Noon(a.dt.datetime):
            @classmethod
            def now(cls, tz=None):
                return a.dt.datetime(2026, 10, 14, 12, tzinfo=a.ZoneInfo('Europe/Brussels')).astimezone(tz or a.dt.timezone.utc)
        with patch.object(a.dt, 'datetime', Noon), patch_everywhere(a, 'telegram', side_effect=lambda *x, **k: (sent.append(x), {'messageId': '7'})[1]):
            a.deliver_one(self.store, self.app.config, edit_cards=False)


class OthersPromises(Base):
    def setUp(self):
        super().setUp()
        self.store.commit_page('work', {}, [mail('promise', '2026-10-10T09:00:00+00:00'),
                                            mail('mine', '2026-10-10T10:00:00+00:00', 'Owner <owner@example.com>', labels=('SENT',))])

    def follow_up(self, **extra):
        return self.app.action('suggest', {'dedupe_key': 'contract', 'title': "Contract from Sam hasn't arrived", 'body': 'Sam promised it by Friday.',
                                           'event_ids': [1], 'awaiting_event_id': 1, 'due': '2099-10-20', 'newer_checked': [2], **extra})

    def test_follow_up_waits_for_the_deadline_and_needs_their_message(self):
        with patch_everywhere(a, 'now', return_value='2026-10-19T10:00:00+00:00'):
            made = self.follow_up()
        self.assertIn('closes itself', made['awaiting'])
        self.assertTrue(made['deliver_after'].startswith('2099-10-21T06:30'))  # the morning after, 08:30 Brussels
        with self.assertRaisesRegex(ValueError, 'awaiting_event_id must be one of event_ids'):  # The owner's own sent email is not someone else's promise
            self.app.action('suggest', {'dedupe_key': 'x', 'title': 'T', 'body': 'B', 'event_ids': [2], 'awaiting_event_id': 2, 'due': '2026-10-16', 'newer_checked': [2]})
        with self.assertRaisesRegex(ValueError, 'needs due'):  # without a deadline it would go out right away
            self.app.action('suggest', {'dedupe_key': 'y', 'title': 'T', 'body': 'B', 'event_ids': [1], 'awaiting_event_id': 1, 'newer_checked': [2]})
        # Told back once for each message, then left out (review_saves.without): message 1 had its turn, so another one's to-do
        self.store.commit_page('work', {}, [mail('other', '2026-10-10T11:00:00+00:00', 'Kim <kim@example.com>', thread='t9')])
        with self.assertRaisesRegex(ValueError, 'awaiting_event_id must be one of event_ids'):
            self.app.action('suggest', {'dedupe_key': 'z', 'title': 'T', 'body': 'B', 'event_ids': [3], 'awaiting_event_id': 2, 'due': '2026-10-16', 'newer_checked': [2]})

    def test_without_its_message_it_still_waits_for_their_deadline(self):
        """Named wrong twice, the message is left out (review_saves.without): the to-do shows no sooner, and has no deadline of the owner's."""
        for due, shows in (('2026-10-20', '2026-10-21T06:30'), ('2099-10-20', '2099-10-21T06:30')):  # tomorrow, and far away
            with self.subTest(due=due), patch_everywhere(a, 'now', return_value='2026-10-19T10:00:00+00:00'):
                with self.assertRaisesRegex(ValueError, 'awaiting_event_id must be one of event_ids'):
                    self.follow_up(dedupe_key=due, awaiting_event_id=2, due=due, separate=True)
                made = self.follow_up(dedupe_key=due, awaiting_event_id=2, due=due, separate=True)
                self.assertTrue(made['deliver_after'].startswith(shows), made['deliver_after'])
                self.assertIsNone(self.q('SELECT due FROM suggestions WHERE id=?', made['id'])['due'])

    def test_closes_itself_when_they_write_first(self):
        sid = self.follow_up()['id']
        # The owner's own message in the thread doesn't count; theirs (a new thread, same address) does.
        self.store.commit_page('work', {}, [mail('nudge', '2026-10-11T09:00:00+00:00', 'Owner <owner@example.com>', labels=('SENT',)),
                                            mail('sent-it', '2026-10-12T09:00:00+00:00', thread='t2', title='The contract')])
        sent = []
        self.deliver(sent)
        self.assertEqual(sent, [])
        self.assertEqual(self.q('SELECT status FROM suggestions WHERE id=?', sid)['status'], 'completed')
        self.assertEqual(self.q('SELECT status FROM deliveries WHERE suggestion_id=?', sid)['status'], 'cancelled')
        self.assertIn('They followed up: The contract', self.q("SELECT feedback FROM decisions WHERE suggestion_id=?", sid)['feedback'])
        self.assertIsNone(self.store.quality(30, '2026-10-30T00:00:00+00:00')['hit_rate'])  # never reached the owner: not counted

    def test_arrives_when_nothing_came(self):
        sid = self.follow_up()['id']
        self.store.commit_page('work', {}, [mail('other', '2026-10-12T09:00:00+00:00', 'Kim <kim@example.com>', thread='t9')])
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET deliver_after='2026-10-14T06:00:00+00:00' WHERE id=?", (sid,))
        sent = []
        self.deliver(sent)
        self.assertEqual(len(sent), 1)
        self.assertEqual(self.q('SELECT status FROM suggestions WHERE id=?', sid)['status'], 'pending')


class HitRate(Base):
    def card(self, key, kind='gmail.message', *choices, status=None):
        n = len(self.store.events(['work'], limit=1000)) + 1
        self.store.commit_page('work', {}, [{**mail(key, a.now()), 'kind': kind}])
        sid = self.store.suggest(key, 'Card ' + key, 'Body', [n])['id']
        for i, choice in enumerate(choices):
            self.store.decide(sid, choice, 'Shorter' if choice == 'other' else '', f'{key}-{i}', 'dashboard')
        return sid

    def test_hit_rate_first_time_and_sources_reach_dashboard_and_reviews(self):
        self.card('a', 'gmail.message', 'accept')
        self.card('b', 'gmail.message', 'accept', 'other')
        self.card('c', 'gmail.message', 'complete')
        self.card('d', 'whatsapp.message', 'reject')
        self.card('e', 'whatsapp.message', 'reject')
        self.card('f', 'whatsapp.message', 'reject')
        self.card('g', 'gmail.message')
        q = self.store.quality()
        self.assertEqual((q['cards'], q['worth_it'], q['dismissed'], q['open'], q['hit_rate']), (7, 3, 3, 1, 50))
        # Both Do it to-dos are still on their way: open, so neither counts as done or right first time yet
        self.assertEqual((q['do_it'], q['settled'], q['done'], q['first_time'], q['outcomes']['open']), (2, 0, 0, 0, 2))
        self.assertEqual((q['done_rate'], q['first_time_rate']), (None, None))
        self.assertEqual(q['by_source']['WhatsApp'], {'worth_it': 0, 'dismissed': 3, 'open': 0})
        summary = self.store.preference_summary()
        self.assertTrue(summary.startswith('Cards in the last 30 days by source'))
        self.assertIn('- WhatsApp: 0 of 3 worth it', summary)
        self.assertIn('- Email: 3 of 3 worth it', summary)
        self.assertEqual(self.store.snapshot(self.app.config['accounts'])['quality']['previous']['hit_rate'], None)

    def test_each_row_says_where_the_to_dos_came_from_in_plain_words(self):
        """Feedback's rows: no internal kinds ("note", "phone", "OpenClaw"), every email in one row, The Machine's own
        problems in one row, a connector under its own name, Other only for what nothing names."""
        for key, kind in [('a', 'gmail.message'), ('b', 'fleet.email'), ('c', 'owner.card'), ('d', 'android.notification'),
                          ('e', 'gateway.alert'), ('f', 'machine.fault'), ('g', 'intercom.conversation'), ('h', 'linkedin.message'),
                          ('i', 'meeting.notes'), ('j', 'rss.item'), ('k', 'made.up')]:
            self.card(key, kind, 'complete')
        rows = {k: v['worth_it'] for k, v in self.store.quality()['by_source'].items()}
        self.assertEqual(rows, {'Email': 2, 'Added by you': 1, 'Phone notifications': 1, 'The Machine itself': 2, 'Intercom': 1,
                                'LinkedIn': 1, 'Meeting notes': 1, 'RSS feed': 1, 'Other': 1})  # what reviews and learnings read
        shown = {k: v['worth_it'] for k, v in self.store.quality_report()['by_source'].items()}
        self.assertEqual(shown, {('Android notifications' if k == 'Phone notifications' else k): n for k, n in rows.items()})  # Feedback
        en = a.json.loads((Path(a.__file__).parent / 'i18n' / 'en.json').read_text())
        for kind in [*a.TODO_SOURCE, 'rss.item', 'zoom.summary', 'docs.comment', 'none']:
            label = a.todo_source(kind)
            self.assertTrue((label[:1].isupper() or re.match(r'i[A-Z]', label)) and label in en, (kind, label))  # capitalized (iMessage as it is), and every language has it

    def test_trend_per_local_day_and_week(self):
        at = {'a': '2026-10-14T21:30:00+00:00', 'b': '2026-10-14T22:30:00+00:00', 'c': '2026-10-12T08:00:00+00:00', 'd': '2026-10-08T08:00:00+00:00'}
        ids = {k: self.card(k, 'gmail.message', choice) for k, choice in [('a', 'accept'), ('b', 'reject'), ('c', 'accept'), ('d', 'reject')]}
        with self.store.connect() as db:
            for k, sid in ids.items():
                db.execute('UPDATE suggestions SET created_at=? WHERE id=?', (at[k], sid))
                db.execute('UPDATE decisions SET created_at=? WHERE suggestion_id=?', (at[k], sid))
        with patch_everywhere(a, 'now', return_value='2026-10-15T10:00:00+00:00'):
            t = self.store.quality_trend()
        days = {d['start']: d for d in t['daily']}
        self.assertEqual((len(t['daily']), t['daily'][-1]['start'], len(t['weekly']), t['weekly'][-1]['start']), (14, '2026-10-15', 8, '2026-10-12'))
        self.assertEqual((days['2026-10-14']['worth_it'], days['2026-10-14']['dismissed']), (1, 0))  # 23:30 local
        self.assertEqual((days['2026-10-15']['dismissed'], days['2026-10-15']['hit_rate']), (1, 0))  # 00:30 local
        self.assertEqual([(w['worth_it'], w['dismissed'], w['hit_rate']) for w in t['weekly'][-2:]], [(0, 1, 0), (2, 1, 67)])
        self.assertEqual(t['first'], '2026-10-08')  # the first decided to-do, in local time: the chart starts there
        with self.store.connect() as db:  # an open to-do made earlier doesn't move the start
            db.execute("UPDATE suggestions SET status='pending' WHERE id=?", (ids['d'],))
            db.execute('DELETE FROM decisions WHERE suggestion_id=?', (ids['d'],))
        with patch_everywhere(a, 'now', return_value='2026-10-15T10:00:00+00:00'):
            self.assertEqual(self.store.quality_trend()['first'], '2026-10-12')
        self.assertIn('trend', self.store.quality_report())
        # how many decided to-dos How it's going waits for (QUALITY_ENOUGH), so the page says it and counts toward it
        self.assertEqual(self.store.quality_report()['enough'], 3)

    def test_the_report_reads_once_and_says_what_each_period_alone_says(self):
        at = a.dt.datetime.fromisoformat('2026-10-15T10:00:00+00:00')
        backs = (0, 3, 29, 30, 31, 45, 59, 60, 61, 90)  # both sides of each period's edges
        ids = [self.card(f'e{n}', 'gmail.message', 'accept' if n % 2 else 'reject') for n in range(len(backs))]
        with self.store.connect() as db:
            for n, (sid, back) in enumerate(zip(ids, backs)):
                made = (at - a.dt.timedelta(days=back, hours=1)).isoformat()
                db.execute('UPDATE suggestions SET created_at=?,status=? WHERE id=?', (made, 'completed' if n % 2 else 'rejected', sid))
                db.execute('UPDATE decisions SET created_at=? WHERE suggestion_id=?', (made, sid))
        with patch_everywhere(a, 'now', return_value=at.isoformat()):
            report = self.store.quality_report()
            alone, before = self.store.quality(30), self.store.quality(30, (at - a.dt.timedelta(days=30)).isoformat())
            self.assertEqual({k: report[k] for k in alone if k != 'by_source'}, {k: v for k, v in alone.items() if k != 'by_source'})
            self.assertEqual(report['previous'], {k: before[k] for k in report['previous']})
            self.assertEqual(report['trend'], self.store.quality_trend())
        self.assertEqual((alone['cards'], before['cards']), (3, 4))

    def test_the_report_is_kept_between_polls_until_a_to_do_or_decision_changes(self):
        """Every status poll sends the quality report: worked out once, then kept until a to-do, a decision, a send or a
        rule changes (or the minute turns), each caller with its own copy."""
        sid = self.card('a', 'gmail.message', 'accept')
        at = a.dt.datetime.fromisoformat(a.now())
        with patch_everywhere(a, 'now', return_value=at.isoformat()), \
                patch.object(self.store, '_quality_rows', wraps=self.store._quality_rows) as read:
            first = self.store.quality_report()
            first['trend']['daily'].clear()  # a caller's change stays its own
            self.assertEqual(self.store.quality_report(), {**first, 'trend': self.store.quality_report()['trend']})
            self.assertEqual(len(self.store.quality_report()['trend']['daily']), 14)
            self.assertEqual(read.call_count, 1)  # this period, the one before and the trend: one read
            self.assertEqual(first['worth_it'], 1)
            self.store.decide(sid, 'reject', '', 'r1', 'dashboard')
            with self.store.connect() as db:
                db.execute("UPDATE suggestions SET status='rejected' WHERE id=?", (sid,))
            self.assertEqual((self.store.quality_report()['dismissed'], read.call_count), (1, 2))  # read again
        with patch_everywhere(a, 'now', return_value=(at + a.dt.timedelta(minutes=1)).isoformat()):
            self.assertEqual(self.store.quality_report()['dismissed'], 1)  # the next minute: read again, same counts


class DoItOutcomes(HitRate):
    """Done counts a Do it to-do only once it settled as done: Do it with nothing finished yet is open, not a success."""

    def sent(self, sid):
        with self.store.connect() as db:
            job = 'job-' + sid
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES(?,?,?,'{}','sent',?,?,'ap','dashboard','r')", (job, sid, 'rev-' + sid, a.now(), a.now()))
            self.store._decide(db, sid, 'complete', 'Sent', 'sent:' + job, 'assistant')

    def by_itself(self, sid, prefix, source, lapsed=False):
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()
            store_decisions.close_by_itself(db, row, prefix + sid, 'Looks done', source, a.now(), 24, lapsed=lapsed)

    def test_each_way_a_do_it_to_do_ends_counts_once_and_as_what_it_was(self):
        self.card('open', 'gmail.message', 'accept')  # its run never finished
        self.sent(self.card('sent', 'gmail.message', 'accept'))
        self.sent(self.card('changed', 'gmail.message', 'accept', 'other'))
        self.card('marked', 'gmail.message', 'accept', 'complete')
        self.by_itself(self.card('elsewhere', 'gmail.message', 'accept'), 'handled:', 'handled')
        self.card('dismissed', 'gmail.message', 'accept', 'reject')
        self.by_itself(self.card('lapsed', 'gmail.message', 'accept'), 'expired:', 'expiry', lapsed=True)
        self.card('reopened', 'gmail.message', 'accept', 'complete', 'reopen')
        self.card('twice', 'gmail.message', 'accept', 'snooze', 'accept', 'complete')  # a second Do it is no second success
        q = self.store.quality()
        self.assertEqual(q['outcomes'], {'confirmed': 2, 'owner_done': 2, 'elsewhere': 1, 'not_needed': 1, 'expired': 1, 'open': 1, 'reopened': 1})
        self.assertEqual((q['do_it'], q['settled'], q['done'], q['done_rate']), (9, 7, 5, 71))
        self.assertEqual((q['first_time'], q['first_time_rate']), (4, 80))  # of the 5 done, the changed one needed a correction
        # Worth it reads as before: a to-do that lapsed by itself stays out of it
        self.assertEqual((q['cards'], q['worth_it'], q['dismissed']), (8, 7, 1))

    def test_a_to_do_folded_into_another_counts_there_only(self):
        sid = self.card('own', 'gmail.message', 'accept')
        with self.store.connect() as db:
            todo_moves.transition(db, sid, 'rejected', 'merged')
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('m1',?,'merge','','dashboard',?)", (sid, a.now()))
        self.assertEqual((self.store.quality()['do_it'], self.store.quality()['outcomes']['not_needed']), (0, 0))

    def test_a_late_result_counts_in_the_period_the_to_do_was_made(self):
        start = a.dt.datetime.fromisoformat('2026-10-15T10:00:00+00:00')
        with patch_everywhere(a, 'now', return_value=(start - a.dt.timedelta(days=40)).isoformat()):
            old = self.card('old', 'gmail.message', 'accept')
        with patch_everywhere(a, 'now', return_value=start.isoformat()):
            before = self.store.quality(30, (start - a.dt.timedelta(days=30)).isoformat())
            self.assertEqual((before['do_it'], before['done'], before['outcomes']['open']), (1, 0, 1))
            self.sent(old)  # the step went out 40 days later
            before, current = self.store.quality(30, (start - a.dt.timedelta(days=30)).isoformat()), self.store.quality(30)
        self.assertEqual((before['done'], before['outcomes']['confirmed'], before['outcomes']['open']), (1, 1, 0))
        self.assertEqual((current['do_it'], current['done']), (0, 0))  # not again in the period it settled in

    def test_too_few_closed_to_dos_show_no_share(self):
        for key in ('a', 'b'):
            self.card(key, 'gmail.message', 'accept', 'complete')
        self.card('c', 'gmail.message', 'accept')
        q = self.store.quality()
        self.assertEqual((q['done'], q['settled'], q['done_rate'], q['first_time_rate']), (2, 2, None, None))
        self.card('d', 'gmail.message', 'accept', 'reject')
        q = self.store.quality()
        self.assertEqual((q['settled'], q['done_rate'], q['first_time_rate']), (3, 67, None))  # 2 done: still too few for First try
        report = self.store.quality_report()
        self.assertEqual(set(report['previous']), {'hit_rate', 'done_rate', 'first_time_rate', 'cards'})
        self.assertTrue({'done_rate', 'first_time_rate'} <= set(report['trend']['weekly'][-1]))


class CheckBeforeSaving(Base):
    def setUp(self):
        super().setUp()
        self.store.commit_page('work', {}, [mail('one', a.now())])
        self.sid = self.store.suggest('task', 'Reply to Sam', 'I can draft it.', [1])['id']
        self.store.decide(self.sid, 'accept', '', 'go', 'telegram')

    def save(self, body, **extra):
        email = {'kind': 'email', 'account_id': 'work', 'to': ['sam@example.com'], 'subject': 'Contract', 'body': body}
        return self.app.action('prepare', {'suggestion_id': self.sid, 'body': 'Drafted.', 'next_action': email, **extra})

    def test_placeholders_and_missing_attachments_go_back_to_the_run(self):
        with self.assertRaisesRegex(ValueError, r'Check before saving: .*placeholder \(\[Name\]\).*mentions an attachment'):
            self.save('Hi [Name], please find attached the contract.\n\nCheers,\n\nAlex')
        self.assertEqual(self.q('SELECT status FROM suggestions WHERE id=?', self.sid)['status'], 'accepted')
        with self.assertRaisesRegex(ValueError, 'no email next action'):
            self.app.action('prepare', {'suggestion_id': self.sid, 'body': 'Draft:\nSubject: Contract\nHi Sam'})
        self.assertEqual(self.save('Hi Sam, thanks for the attached invoice.\n\nCheers,\n\nAlex')['status'], 'prepared')

    def test_checked_saves_a_deliberate_one(self):
        self.assertEqual(self.save('Hi Sam, see attached [TBD].\n\nCheers,\n\nAlex', checked=True)['status'], 'prepared')


class NotesRulesAndOutcome(Base):
    def setUp(self):
        super().setUp()
        self.store.commit_page('work', {}, [mail('one', a.now())])
        self.sid = self.store.suggest('task', 'Reply to Sam', 'I can draft it.', [1])['id']
        self.store.decide(self.sid, 'accept', '', 'go', 'telegram')

    def run_job(self):
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running'")
            return db.execute('SELECT job_id FROM preparations').fetchone()[0]

    def save(self, **extra):
        return self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.run_job(), 'body': 'Drafted.', **extra})

    def test_results_say_whether_they_are_finished(self):
        with self.assertRaisesRegex(ValueError, 'Say whether the job is finished'):
            self.save()
        with self.assertRaisesRegex(ValueError, 'Say whether the job is finished'):
            self.save(outcome='needs_you')
        self.save(outcome='needs_you', needs='Approve the send.')
        row = dict(self.store.snapshot(self.app.config['accounts'])['suggestions'][0])
        self.assertTrue(a.card(row).endswith('Needs you: Approve the send.'))
        self.store.decide(self.sid, 'other', 'Go ahead and put it live', 'go2', 'telegram')
        self.save(outcome='done', note_kind='continue')
        row = dict(self.store.snapshot(self.app.config['accounts'])['suggestions'][0])
        self.assertTrue(a.card(row).endswith('Finished. Mark it done if it looks right.'))

    def test_needs_that_is_too_long_is_named_in_the_refusal(self):
        # A run that had given outcome:'needs_you' was told to say whether the job is finished, over a needs of more than
        # 200 characters: it sent the same needs three times and ended with nothing saved (2026-11-25).
        long = 'Can you upload ' + 'the next missing document, ' * 8 + 'or say where it is?'
        self.assertGreater(len(long), 200)
        for outcome in ('needs_you', 'already_done'):  # already_done too: dropped, what is left would read as done
            with self.assertRaises(ValueError) as refused:
                self.save(outcome=outcome, needs=long)
            self.assertIn(f'needs is {len(long)} characters and the limit is 200', str(refused.exception))
            self.assertNotIn('Say whether', str(refused.exception))
        with self.store.connect() as db:  # nothing was saved meanwhile
            self.assertEqual(db.execute('SELECT status FROM preparations').fetchone()[0], 'running')
        self.assertEqual(self.save(outcome='needs_you', needs='x' * 200)['status'], 'prepared')
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute('SELECT outcome FROM suggestions').fetchone()[0])['needs'], 'x' * 200)

    def test_the_run_is_told_how_long_needs_may_be(self):
        prompt = a.preparation_prompt({'job_id': 'j' * 16, 'suggestion_id': self.sid})
        self.assertIn('needs and waiting_on are each at most 200 characters', prompt)

    def test_an_answer_is_not_a_finished_task(self):
        # The owner asked what Do it would do: the answer is ready, the task itself isn't, so Do it leads again.
        self.store.decide(self.sid, 'other', 'What exactly would you do when I tap Do it?', 'q1', 'dashboard')
        self.save(outcome='answered', note_kind='new_ask')
        row = dict(self.store.snapshot(self.app.config['accounts'])['suggestions'][0])
        card = a.card(row)
        self.assertIn('Answered. Nothing done yet.', card)
        self.assertNotIn('Finished', card);self.assertNotIn('Mark it done', card)
        self.assertEqual([b['label'] for b in a.controls(row)['blocks'][0]['buttons']][0], 'Do it')
        self.store.decide(self.sid, 'accept', '', 'go-now', 'dashboard')
        self.assertEqual(self.store.snapshot(self.app.config['accounts'])['suggestions'][0]['status'], 'accepted')

    def test_a_task_found_already_done_shows_that_once(self):
        # Nothing to approve: no buttons allowed, and a later handled hint doesn't add a second line.
        with self.assertRaisesRegex(ValueError, 'nothing left to approve'):
            self.save(outcome='already_done', next_actions=[{'kind': 'prepare', 'label': 'Apply the fix', 'instructions': 'Apply the fix to the form'}])
        self.save(outcome='already_done', note_kind=None)
        self.store.commit_page('work', {}, [mail('two', a.now())])
        self.store.looks_handled(self.sid, 'Sam replied to it himself.', [2])
        row = dict(self.store.snapshot(self.app.config['accounts'])['suggestions'][0])
        card = a.card(row)
        self.assertIn('Looks done already. Mark it done if that’s right.', card)
        self.assertNotIn('Looks handled', card)
        self.assertNotIn('approve', card)

    def test_a_step_still_open_is_waiting_not_done(self):
        # Done means nothing is left for anyone: a hotfix waiting on review is an open to-do waiting on that step.
        with self.assertRaisesRegex(ValueError, 'waiting_on'):
            self.save(outcome='waiting')
        # Given both a done verdict and an open step, the open step wins
        self.save(outcome='already_done', waiting_on='the hotfix review by Sam', note_kind=None)
        row = dict(self.store.snapshot(self.app.config['accounts'])['suggestions'][0])
        outcome = json.loads(row['outcome'])
        self.assertTrue(outcome.pop('until'))  # every wait comes back by itself
        self.assertEqual(outcome, {'state': 'waiting', 'waiting_on': 'the hotfix review by Sam'})
        self.assertFalse(a.looks_done(row))
        self.assertIn('Waiting on: the hotfix review by Sam.', a.card(row))
        self.assertNotIn('Looks done', a.card(row))
        with self.store.connect() as db:
            self.assertEqual(a.waiting_count(db), 0)  # open, but nothing for the owner until that step moves
        self.save(outcome='already_done', needs='merge the branch to staging', note_kind=None, body='On a separate branch.')
        row = dict(self.store.snapshot(self.app.config['accounts'])['suggestions'][0])
        self.assertEqual(json.loads(row['outcome'])['state'], 'needs_you')
        self.assertFalse(a.looks_done(row))

    def test_change_notes_are_sorted_and_count_as_what_they_were(self):
        self.save(outcome='needs_you', needs='approve the send')
        self.store.decide(self.sid, 'other', 'Always put a blank line before my name', 'n1', 'telegram')
        with self.assertRaisesRegex(ValueError, "Say what the owner's Change note was"):
            self.save(outcome='needs_you', needs='approve the send')
        self.save(outcome='needs_you', needs='approve the send', note_kind='style')
        self.store.decide(self.sid, 'other', 'try again', 'n2', 'telegram')
        self.save(outcome='needs_you', needs='approve the send', note_kind='continue')
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT decision_id,kind FROM note_kinds ORDER BY decision_id')], [('n1', 'style'), ('n2', 'continue')])
        q = self.store.quality()
        self.assertEqual((q['do_it'], q['done'], q['first_time'], q['no_nudge'], q['outcomes']['open']), (1, 0, 0, 0, 1))  # prepared, not done
        self.assertEqual(self.store.quality_report()['notes'], {'style': 1, 'fact': 0, 'continue': 1, 'new_ask': 0, 'unsorted': 0})
        self.store.decide(self.sid, 'complete', '', 'n3', 'dashboard')
        q = self.store.quality()
        self.assertEqual((q['done'], q['first_time'], q['no_nudge'], q['outcomes']['owner_done']), (1, 0, 0, 1))
        with self.store.connect() as db:  # keep going alone: right first time, but nudged
            db.execute("DELETE FROM decisions WHERE id='n1'")
        q = self.store.quality()
        self.assertEqual((q['first_time'], q['no_nudge'], q['first_time_rate']), (1, 0, None))  # one done to-do: too few for a share

    def test_draft_rules_reach_drafts_and_mark_the_chart(self):
        self.store.decide(self.sid, 'other', 'Always use my HTML signature. Sam left Example Corp by the way', 'n1', 'telegram')
        rule = self.app.action('remember_fact', {'text': 'Use the HTML signature in every reply.', 'decision_id': 'n1', 'kind': 'draft',
                                                 'quote': 'Always use my HTML signature'})
        fact = self.app.action('remember_fact', {'text': 'Sam left Example Corp.', 'decision_id': 'n1', 'quote': 'Sam left Example Corp'})
        with self.assertRaises(ValueError):
            self.app.action('remember_fact', {'text': 'Something else here', 'decision_id': 'n1', 'kind': 'mood'})
        self.assertEqual(self.store.facts_text(kind='draft'), '- Use the HTML signature in every reply.')
        self.assertEqual(self.store.facts_text(), '- Sam left Example Corp.')
        prompt = a.preparation_prompt({'job_id': 'j' * 16, 'suggestion_id': self.sid}, self.store.facts_text(), rules=self.store.facts_text(kind='draft'))
        self.assertIn("Draft rules from the owner's notes", prompt)
        self.assertIn('- Use the HTML signature in every reply.', prompt)
        self.store.forget_fact(rule['id'])
        self.store.forget_fact(fact['id'])
        texts = [c['text'] for c in self.store.rule_changes('2000-01-01')]
        self.assertEqual(texts, ['Draft rule: Use the HTML signature in every reply.', 'Removed draft rule: Use the HTML signature in every reply.'])
        rules = Path(self.temp.name) / 'AGENTS.md'
        rules.write_text('one')
        self.store.note_rule_files([rules])
        self.store.note_rule_files([rules])
        rules.write_text('two')
        self.store.note_rule_files([rules])
        self.assertEqual([c['text'] for c in self.store.rule_changes('2000-01-01')][2:], ['AGENTS.md tracked', 'AGENTS.md edited'])


if __name__ == '__main__':
    unittest.main()
