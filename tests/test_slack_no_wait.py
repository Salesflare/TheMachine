"""A to-do doesn't wait for Slack when it needn't, and never long (2026-12-29: a Do it stood still for 43 minutes over one
direct message, among 165 conversations that kept asking for reads of their own). A made-up Slack that gives one read a
turn, three minutes apart; the clock is the test's own. Nothing real is read or sent."""
import datetime as dt
import time
import unittest
from unittest import mock

import test_slack_read_now as base
from machine import browser
from machine.app import sync as app_sync
from machine.runs import preparation_state
from machine.sources import slack as slack_source

DAY, TURN = 86400, 180
KEY = 't0studio01:u0riley01'
SLACK = {**base.SLACK, 'fair_incremental': True}
CHANNELS = [f'C0{n:08d}' for n in range(50)] + [f'D0{n:08d}' for n in range(50)] + [f'G0{n:08d}' for n in range(65)]
DM = CHANNELS[90]


class BusySlack:
    """One read (history or replies) a turn, as the collector's pace gives; direct messages' checks are free."""

    def __init__(self, clock):
        self.clock, self.said, self.reads = clock, {}, []

    def profile(self):
        pass

    def say(self, channel, ts, text='Made up.', thread=None, **more):
        self.said.setdefault(channel, []).append({'type': 'message', 'ts': ts, 'user': 'U0LEO0002', 'text': text, **({'thread_ts': thread} if thread else {}), **more})

    def get(self, method, params=None):
        p = params or {}
        if method not in ('conversations.history', 'conversations.replies'):
            return {}
        self.reads.append((p['channel'], p.get('ts')))
        rows = [m for m in self.said.get(p['channel'], []) if (p['ts'] in (m['ts'], m.get('thread_ts')) if p.get('ts') else m.get('thread_ts', m['ts']) == m['ts'])]
        return {'messages': [m for m in rows if m['ts'] == p.get('ts') or float(p['oldest']) <= float(m['ts']) <= float(p['latest'])]}


class NoWait(base.Blocker):
    accounts = [SLACK, base.MAIL]
    test_a_run_that_needs_slack_offers_connect_slack_and_never_a_setting = None

    def setUp(self):
        super().setUp()
        self.clock = [time.time()]
        clock = mock.patch('time.time', lambda: self.clock[0]); clock.start(); self.addCleanup(clock.stop)
        key = mock.patch('machine.sources.slack_api.key', return_value=KEY); key.start(); self.addCleanup(key.stop)
        self.slack, start = BusySlack(self.clock), self.clock[0]
        kinds = {'C': 'channel', 'D': 'dm', 'G': 'group'}
        self.store.commit_page('work-slack', {
            'mode': 'incremental', 'phase': 'scan', 'index': 0, 'after': f'{start - 7 * DAY:.6f}', 'next_discovery': start + DAY,
            'titles_named': True, 'deleted_cleared': True, 'channels': [
                {'id': c, 'name': c.lower(), 'type': kinds[c[0]], 'threads': [], 'last_scan': f'{start - 7200:.6f}', 'last_activity': start - 8000,
                 'due': start + DAY, 'next_full': start + DAY} for c in CHANNELS]}, [])

    def stamp(self, ago=0):
        return f'{self.clock[0] - ago:.6f}'

    def turn(self, n=1, after=TURN):
        """The collector's next turns: one read each, with a pause before it."""
        for _ in range(n):
            self.clock[0] += after
            before = len(self.slack.reads)
            app_sync.sync_slack(self.store, {}, SLACK, self.slack)
            self.assertLessEqual(len(self.slack.reads) - before, 1)  # never more calls

    def wake(self, channel, thread=''):
        self.clock[0] += .01
        self.app.slack_woken({'source': 'slack', 'account': KEY, 'conversation': channel, 'thread': thread})

    def read(self, job, channel=DM):
        self.clock[0] += .01
        return self.app.action('slack_read', {'channel': channel, 'job_id': job})

    def ended(self, sid):
        self.app.preparation_step(lambda req: {'status': 'ok'})

    def carried_on(self, sid):
        sent = []
        self.app.preparation_step(lambda req: sent.append(req) or {'status': 'admitted'})
        with self.store.connect() as db:
            return db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()[0], sent

    def from_message(self, sid, ts, thread=None, channel=DM):
        """The to-do comes from this Slack message."""
        event = slack_source.slack_event(SLACK, {'id': channel, 'name': 'x', 'type': 'dm'}, {'ts': ts, 'user': 'U0LEO0002', 'text': 'Can you look?', 'thread_ts': thread or ts})
        self.store.commit_page('work-slack', None, [event], record_sync=False)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET event_ids=(SELECT json_array(id) FROM events WHERE source_id=?) WHERE id=?", (f'{channel}:{ts}', sid))

    # 1. No wait when it isn't needed

    def test_what_was_read_recently_is_the_answer_at_once(self):
        _, job, _ = self.start()
        self.wake(DM)
        self.turn()
        self.clock[0] += 600
        found = self.read(job)
        self.assertEqual(found['status'], 'read')
        self.assertEqual(found['as_of'], dt.datetime.fromtimestamp(self.clock[0] - 600, dt.timezone.utc).isoformat(timespec='minutes'))
        self.assertEqual(len(self.slack.reads), 1)
        self.assertIsNone(slack_source.slack_ask('work-slack', self.channel()))  # and no ask left behind
        self.wake(DM)  # Slack told of a newer message: what is here isn't the newest
        self.assertEqual(self.read(self.start(2)[1])['status'], 'reading')

    def channel(self, channel=DM):
        return next(c for c in self.store.checkpoint('work-slack')['channels'] if c['id'] == channel)

    def test_what_was_read_long_ago_is_read_again_and_a_check_of_a_direct_message_counts(self):
        self.assertEqual(self.read(self.start()[1])['status'], 'reading')
        channel = {**self.channel(CHANNELS[80]), 'checked': self.clock[0] - 300}  # conversations.info showed nothing newer
        self.assertTrue(slack_source.slack_fresh('work-slack', channel))
        reply = {'1700000000.000100': {'oldest': '1700000000.000100', 'bare': False}}
        self.assertFalse(slack_source.slack_fresh('work-slack', channel, reply))  # that check doesn't show a thread's replies

    def test_work_prepared_ahead_never_waits_and_says_how_old_it_is(self):
        sid, job, _ = self.start()
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET basis='{\"kind\":\"ahead\"}' WHERE job_id=?", (job,))
            db.execute('UPDATE suggestions SET early=1 WHERE id=?', (sid,))
        self.wake(DM)
        found = self.read(job)
        self.assertEqual(found['status'], 'read')
        self.assertIn(f"This is up to {found['as_of']}: Slack hasn't read it since", found['note'])
        self.assertEqual(slack_source.slack_ask('work-slack', self.channel())[0], slack_source.WAKE)  # no ask of its own
        with self.store.connect() as db:
            self.assertFalse(preparation_state.slack_parked(db, job))
        with mock.patch.object(self.app, 'handled_people', return_value=['p']), mock.patch.object(self.app, 'handled_wait', return_value=['Leo']), \
                mock.patch('machine.app.handled_check.plain_names', return_value='Leo'), mock.patch.object(self.app, 'handled_since', return_value=[]):
            gate = lambda: self.app.handled_gate(sid, job, [{'kind': 'slack'}])  # noqa: E731
            self.assertIsNone(gate())  # nor is its draft held
            with self.store.connect() as db:
                db.execute("UPDATE preparation_runs SET basis='{\"kind\":\"doit\"}' WHERE job_id=?", (job,))
            self.assertIsNotNone(gate())

    # 2. The order

    def test_a_to_dos_ask_goes_before_165_busy_conversations(self):
        for c in CHANNELS:
            if c != DM:
                self.wake(c)
        self.turn(2)
        _, job, _ = self.start()
        self.assertEqual(self.read(job)['status'], 'reading')
        _, other, _ = self.start(2)
        self.read(other, CHANNELS[3])
        self.wake(DM, self.stamp(4000))  # naming a thread never puts it back
        self.turn(2)
        self.assertEqual([c for c, _ in self.slack.reads], [CHANNELS[0], CHANNELS[1], DM, CHANNELS[3]])
        self.assertEqual((self.read(job)['status'], self.read(other, CHANNELS[3])['status']), ('read', 'read'))
        self.turn(3)  # then the wakes again, the oldest first
        self.assertEqual([c for c, _ in self.slack.reads][4:], [CHANNELS[2], CHANNELS[4], CHANNELS[5]])

    def test_every_busy_conversation_still_gets_its_read(self):
        for c in CHANNELS[:20]:
            self.wake(c)
        for n in range(20):
            self.wake(CHANNELS[n % 3])  # three that never stop
            self.turn()
        self.assertEqual({c for c, _ in self.slack.reads}, set(CHANNELS[:20]))

    def test_a_wake_during_a_read_is_read_again(self):
        self.wake(DM)
        at = self.clock[0]
        slack_source.READ_NOW[('work-slack', DM)][slack_source.WAKE][1] = at + 5
        channel = {**self.channel(), 'last_scan': f'{at + 2:.6f}'}  # that read started before the second message
        self.assertEqual(slack_source.slack_ask('work-slack', channel), (slack_source.WAKE, at + 5))
        self.assertIsNone(slack_source.slack_ask('work-slack', {**channel, 'last_scan': f'{at + 6:.6f}'}))

    def test_a_wakes_threads_dont_hold_up_a_run(self):
        self.wake(CHANNELS[0], self.stamp(4000))
        self.turn()  # its page; its thread is still to come
        _, job, _ = self.start()
        self.read(job)
        self.turn()
        self.assertEqual(self.slack.reads[-1], (DM, None))
        self.turn(2)
        self.assertEqual(self.slack.reads[-1][0], CHANNELS[0])  # and that thread isn't forgotten
        self.assertIsNotNone(self.slack.reads[-1][1])

    # 3. Carrying on

    def test_a_run_carries_on_with_its_page_and_own_thread_and_never_asks_for_it_again(self):
        sid, job, _ = self.start()
        root = self.stamp(9000)
        self.from_message(sid, self.stamp(8900), root)
        self.assertEqual(self.read(job)['status'], 'reading')
        self.ended(sid)
        for ago in (5000, 5100):  # two threads of others, with new replies
            self.slack.say(DM, self.stamp(ago), reply_count=1, latest_reply=self.stamp(10))
        self.slack.say(DM, self.stamp(30), 'It is the second one.', root)
        self.turn(after=70)
        self.assertEqual(self.app.resume_slack_reads(), [])  # an answer in its own thread is still to come
        self.turn(after=70)
        self.assertEqual(self.slack.reads, [(DM, None), (DM, root)])
        self.assertEqual(self.app.resume_slack_reads(), [sid])  # at once, not after the others' threads
        self.wake(DM, root)  # one more message meanwhile
        again, sent = self.carried_on(sid)
        self.assertIn('Slack has read the conversations this run waited for', sent[-1]['message'])
        found = self.read(again)
        self.assertEqual(found['status'], 'read')
        self.assertNotIn("hasn't read it since", found['note'])
        self.assertEqual(len(self.store.events(['work-slack'], event_ids=found['event_ids'])), len(found['event_ids']))
        with self.store.connect() as db:
            self.assertFalse(preparation_state.slack_parked(db, again))

    # 4. While it waits

    def test_a_waiting_to_do_says_so_counts_no_time_and_goes_on_after_three_minutes(self):
        sid, job, _ = self.start()
        self.read(job)
        self.assertIsNone(self.card(sid)['preparation_hold'])  # its run still works
        self.ended(sid)
        card = self.card(sid)
        self.assertEqual((card['preparation_status'], card['preparation_hold'], card['preparation_started_at']), ('running', {'why': 'slack'}, None))
        shown = self.app.preparation_progress(sid)
        self.assertEqual((shown['steps'], shown['started_at']), ([browser.slack_step()], None))
        self.assertEqual(browser.slack_step()['title'], 'Waiting for Slack…')
        self.clock[0] += app_sync.RUN_READ_WAIT - 5
        self.assertEqual(self.app.resume_slack_reads(), [])
        self.clock[0] += 5
        self.assertEqual(self.app.resume_slack_reads(), [sid])  # Slack never came: on with what is here
        again, _ = self.carried_on(sid)
        self.assertEqual(self.read(again)['status'], 'read')
        self.assertIsNone(self.card(sid)['preparation_hold'])
        self.assertNotIn(browser.slack_step(), self.app.preparation_progress(sid)['steps'])


if __name__ == '__main__':
    unittest.main()
