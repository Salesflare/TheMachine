"""A to-do's run reads Slack through the Slack connection, never the browser, and a stuck to-do never sends the owner
into the Machine's settings (agent users 2026-11-09: a founder's Halvorsen to-do said "Browser access is still
disabled; enable it in your Machine's OpenClaw settings" while Slack was connected). The cause: Leo's message came in
on a quiet channel a minute after its last read, and a quiet channel rests a day between reads, so the run found
nothing collected and reached for the browser. Now the run asks the Slack connection to read that conversation next
(slack_read), and a source that isn't connected is one plain tap on the to-do (Connect Slack). Offline: nothing sent."""
import json
import tempfile
import threading
import time
import unittest
from unittest.mock import patch
from pathlib import Path
import machine.app.sync as machine_app_sync
import machine.main as machine_main
from machine.runs import preparation_state
from machine.sources import reading as sources

from machine.sources import slack as slack_source  # noqa: E402
from machine.app import sync as app_sync  # noqa: E402

DAY = 86400
SLACK = {'id': 'work-slack', 'service': 'slack', 'user_id': 'U0RILEY01', 'email': 'riley@studio.example',
         'slack_host': 'studio.slack.com', 'boundary': 'work:Studio'}
MAIL = {'id': 'work-gmail', 'service': 'gmail', 'transport': 'gog', 'email': 'riley@studio.example', 'boundary': 'work:Studio'}


class Fake:
    """Slack's Web API for one workspace: #general (busy), #proj-halvorsen (quiet) and a direct message."""

    def __init__(self, messages):
        self.messages, self.calls = messages, []

    def profile(self):
        pass

    def get(self, method, params=None):
        self.calls.append((method, dict(params or {})))
        found = self.messages.get((params or {}).get('channel'), []) if method == 'conversations.history' else []
        return {'ok': True, 'messages': found, 'has_more': False, 'response_metadata': {'next_cursor': ''}}


class Base(unittest.TestCase):
    accounts = [SLACK, MAIL]

    def setUp(self):
        slack_source.READ_NOW.clear(); self.addCleanup(slack_source.READ_NOW.clear)
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.store.accounts = self.accounts
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': self.accounts, 'prepare_ahead': False, 'database': str(Path(self.temp.name) / 'e.sqlite')}
        self.store.config = self.app.config


class ReadNow(Base):
    def setUp(self):
        super().setUp()
        now = self.now = time.time()
        # Read a minute ago, nothing then; Leo wrote right after. A quiet channel's next read is tomorrow.
        self.store.commit_page('work-slack', {
            'mode': 'incremental', 'phase': 'scan', 'index': 0, 'after': f'{now - 7 * DAY:.6f}', 'next_discovery': now + DAY,
            'titles_named': True, 'channels': [
                {'id': 'C0GENERAL1', 'name': 'general', 'type': 'channel', 'threads': [], 'last_scan': f'{now - 600:.6f}',
                 'last_activity': now - 3000, 'due': now + 3000, 'next_full': now + DAY},
                {'id': 'C0HALVORS1', 'name': 'proj-halvorsen', 'type': 'channel', 'threads': [], 'last_scan': f'{now - 60:.6f}',
                 'due': now + DAY, 'next_full': now + DAY},
                {'id': 'D0LEO00001', 'name': 'DM U0LEO0002', 'type': 'dm', 'threads': [], 'last_scan': f'{now - 60:.6f}',
                 'due': now + 600, 'next_full': now + DAY}]}, [])
        self.slack = Fake({'C0HALVORS1': [{'type': 'message', 'ts': f'{now - 30:.6f}', 'user': 'U0LEO0002',
                                          'text': 'Two homepage directions for Halvorsen are ready for a first look.'}]})

    def read(self, **args):
        return self.app.action('slack_read', {'channel': '#proj-halvorsen', **args})

    def test_before_slacks_first_conversations_a_to_dos_run_carries_on_and_never_waits(self):
        """No conversation is known yet: a run told to call again in a few minutes slept and asked until its time was up."""
        with patch.object(self.store, 'checkpoint', return_value={}):
            chat, run = self.read(), self.read(job_id='a-run')
        self.assertEqual((chat['status'], run['status']), ('reading', 'reading'))
        self.assertIn('Call slack_read again', chat['note'])
        self.assertNotIn('wait_seconds', run)
        self.assertIn("Don't wait, sleep or ask again: carry on with what you have", run['note'])
        self.assertIn("tell the owner plainly that you couldn't read this conversation", run['note'])  # them, never the person written to

    def test_a_quiet_channel_waits_a_day_unless_a_run_asks_for_it(self):
        self.assertFalse(machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)['more'])
        self.assertEqual(self.slack.calls, [])  # nothing due: Leo's message would wait until tomorrow
        asked = self.read()
        self.assertEqual((asked['status'], asked['channel'], asked['account_id']), ('reading', 'proj-halvorsen', 'work-slack'))
        self.assertIn('call slack_read again', asked['note'])
        self.assertEqual(self.read()['status'], 'reading')  # asking again changes nothing until the read is in
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        self.assertEqual([(m, p['channel']) for m, p in self.slack.calls], [('conversations.history', 'C0HALVORS1')])  # first, before #general
        found = self.read()
        self.assertEqual(found['status'], 'read')
        events = self.store.events(['work-slack'], event_ids=found['event_ids'])
        self.assertEqual([e['body'] for e in events], ['Two homepage directions for Halvorsen are ready for a first look.'])
        self.assertIn('events', found['note'])
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        self.assertEqual(len(self.slack.calls), 1)  # once read, it rests as before

    def test_a_run_s_read_answers_at_once_and_a_repeat_lists_only_what_is_new(self):
        """A run slept with exec, polled that process and asked again, each turn resending its whole session; then a
        call that waited for the read cost a model turn every few seconds under Code Mode (2026-11-30). Now the call
        answers at once, also with an older plugin's _wait, and a run told 'reading' ends its turn."""
        started = time.monotonic()
        late = self.read(job_id='run1', _wait=240)
        self.assertLess(time.monotonic() - started, 2)
        self.assertEqual(late['status'], 'reading')
        self.assertIn('end your turn', late['note'])
        for never in ('Sleep', 'wait_seconds'):
            self.assertNotIn(never, late['note'] + ' '.join(late))
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        found = self.read(job_id='run1')
        self.assertEqual(found['status'], 'read')
        self.assertEqual(len(found['event_ids']), 1)
        self.assertEqual(self.read(job_id='run1')['status'], 'reading')  # asked anew
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        again = self.read(job_id='run1')  # read anew, nothing new in it since
        self.assertEqual((again['status'], again['event_ids'], again['listed_before']), ('read', [], 1))
        self.assertIn('Nothing new since your last read', again['note'])
        self.assertEqual(self.read(job_id='run2')['status'], 'reading')  # another run starts its own

    def test_by_id_too_and_a_conversation_they_are_not_in_is_named_plainly(self):
        self.assertEqual(self.read(channel='slack:C0HALVORS1')['status'], 'reading')
        gone = self.read(channel='#design-crit')
        self.assertEqual(gone['status'], 'not_found')
        self.assertIn('#proj-halvorsen', gone['conversations'])
        with self.assertRaisesRegex(ValueError, 'channel'):
            self.read(channel=' ')

    def test_a_channel_slack_refuses_ends_the_ask(self):
        class Refusing(Fake):
            def get(self, method, params=None):
                raise sources.SourceError('slack_not_in_channel:' + method)
        self.read()
        machine_app_sync.sync_slack(self.store, {}, SLACK, Refusing({}))  # the other conversations are read as before
        self.assertEqual(self.read()['status'], 'cannot_read')
        self.assertFalse(slack_source.READ_NOW)


class Paged(Fake):
    """Every history read has another page (a busy conversation's daily replay), unless it only asks for the last day."""

    def __init__(self, now, messages=None):
        super().__init__(messages or {})
        self.now = now

    def get(self, method, params=None):
        page = super().get(method, params)
        if method == 'conversations.history' and float(params['oldest']) < self.now - DAY and params.get('cursor') != 'p4':
            cursor = 'p%d' % (int(str(params.get('cursor') or 'p0')[1:]) + 1)
            page.update(has_more=True, response_metadata={'next_cursor': cursor})
        return page


class Quick(Base):
    """A run that waits on Slack reads waited through other conversations' daily replays, a page every few minutes, and the
    asked one's own (five reads for one conversation, 2026-11-25): twelve minutes in, its turn was stopped."""

    def setUp(self):
        super().setUp()
        now = self.now = time.time()
        self.known = [f'{now - 2 * DAY:.6f}', f'{now - 3 * DAY:.6f}']
        self.store.commit_page('work-slack', {
            'mode': 'incremental', 'phase': 'scan', 'index': 0, 'after': f'{now - 7 * DAY:.6f}', 'next_discovery': now + DAY,
            'titles_named': True, 'channels': [
                {'id': 'C0GENERAL1', 'name': 'general', 'type': 'channel', 'threads': [], 'last_scan': f'{now - 600:.6f}',
                 'last_activity': now - 3000, 'due': now - 60, 'next_full': now - 60},
                {'id': 'C0HALVORS1', 'name': 'proj-halvorsen', 'type': 'channel', 'threads': list(self.known),
                 'last_scan': f'{now - 7200:.6f}', 'due': now + 60, 'next_full': now - 60, 'next_thread_index': 1}]}, [])

    def sync(self, slack, account=SLACK):
        return machine_app_sync.sync_slack(self.store, {}, account, slack)

    def channel(self, channel_id='C0HALVORS1'):
        return next(c for c in self.store.checkpoint('work-slack')['channels'] if c['id'] == channel_id)

    def ask(self):
        return self.app.action('slack_read', {'channel': '#proj-halvorsen'})

    def test_one_read_takes_one_turn_and_leaves_the_replay_and_the_threads_for_its_own(self):
        for account in (SLACK, {**SLACK, 'fair_incremental': True}):
            with self.subTest(fair=account.get('fair_incremental')):
                self.setUp()
                slack, before = Paged(self.now), self.channel()
                self.ask()
                self.sync(slack, account)
                self.assertEqual([(m, p['channel']) for m, p in slack.calls], [('conversations.history', 'C0HALVORS1')])
                self.assertEqual(self.ask()['status'], 'read')
                after = self.channel()
                self.assertEqual((after['threads'], after['due'], after['next_full'], after['next_thread_index']),
                                 (self.known, before['due'], before['next_full'], 1))
                slack_source.READ_NOW.clear()

    def test_a_thread_with_a_new_reply_is_read_with_it_and_one_without_is_not(self):
        started, quiet = f'{self.now - 8000:.6f}', f'{self.now - 8100:.6f}'
        slack = Paged(self.now, {'C0HALVORS1': [
            {'type': 'message', 'ts': quiet, 'user': 'U0LEO0002', 'text': 'Done', 'reply_count': 1, 'latest_reply': f'{self.now - 8050:.6f}'},
            {'type': 'message', 'ts': started, 'user': 'U0LEO0002', 'text': 'Look', 'reply_count': 2, 'latest_reply': f'{self.now - 30:.6f}'}]})
        self.ask()
        self.sync(slack)
        self.assertEqual(self.ask()['status'], 'reading')  # its thread is still to come
        self.sync(slack)
        self.assertEqual([(m, p.get('ts')) for m, p in slack.calls], [('conversations.history', None), ('conversations.replies', started)])
        self.assertEqual(self.ask()['status'], 'read')
        self.assertEqual(set(self.channel()['threads']), {*self.known, quiet, started})  # known for its own turns

    def test_a_replay_under_way_is_set_aside_and_carries_on_where_it_was(self):
        slack = Paged(self.now)
        self.sync(slack)
        self.sync(slack)  # general's daily replay, two of its five pages
        self.ask()
        self.sync(slack)
        self.assertEqual([(p['channel'], p.get('cursor')) for _, p in slack.calls],
                         [('C0GENERAL1', None), ('C0GENERAL1', 'p1'), ('C0HALVORS1', None)])
        self.assertEqual(self.ask()['status'], 'read')
        while self.sync(slack)['more']:
            pass
        self.assertEqual([p.get('cursor') for _, p in slack.calls if p['channel'] == 'C0GENERAL1'], [None, 'p1', 'p2', 'p3', 'p4'])
        self.assertGreater(self.channel('C0GENERAL1')['next_full'], self.now)
        self.assertNotIn('set_aside', self.store.checkpoint('work-slack'))

    def test_the_asked_conversation_s_own_replay_is_set_aside_too_and_its_newest_read_stands(self):
        state = self.store.checkpoint('work-slack')
        state['channels'][1]['due'] = self.now - 9 * DAY  # its replay comes first
        self.store.commit_page('work-slack', state, [])
        slack = Paged(self.now)
        self.sync(slack)
        self.ask()
        self.sync(slack)
        newest = self.channel()['last_scan']
        self.assertEqual(self.ask()['status'], 'read')
        for _ in range(12):
            self.sync(slack)
        self.assertGreaterEqual(float(self.channel()['last_scan']), float(newest))
        self.assertEqual(sum(p['channel'] == 'C0HALVORS1' and p['oldest'] < f'{self.now - DAY:.6f}' for m, p in slack.calls
                             if m == 'conversations.history'), 5)  # its five pages, each once

    def test_the_asked_conversation_s_first_read_is_never_set_aside(self):
        """No quick read comes before it: set aside, it started over in full, and then the old one carried on too."""
        for first in ({'last_scan': None}, {}):
            with self.subTest(first=first):
                self.setUp()
                state = self.store.checkpoint('work-slack')
                state['channels'][1].update(due=self.now - 9 * DAY, threads=[], **first)
                if not first:
                    state['step'] = 'deepen'
                self.store.commit_page('work-slack', state, [])
                slack = Paged(self.now)
                if not first:  # a first import's step, under way for this conversation
                    state['channels'][1]['deepen'] = f'{self.now - DAY:.6f}'
                    state.update(index=1, scan={'oldest': f'{self.now - 7 * DAY:.6f}', 'latest': f'{self.now - DAY:.6f}', 'phase': 'history', 'thread_index': 0,
                                                'threads': [], 'full': True, 'step': 'deepen'})
                    self.store.commit_page('work-slack', state, [])
                self.sync(slack)
                self.ask()
                self.sync(slack)
                self.assertNotIn('set_aside', self.store.checkpoint('work-slack'))
                for _ in range(8):
                    self.sync(slack)
                pages = [p.get('cursor') for m, p in slack.calls if p['channel'] == 'C0HALVORS1' and m == 'conversations.history' and float(p['oldest']) < self.now - DAY]
                self.assertEqual(pages[:5], [None, 'p1', 'p2', 'p3', 'p4'])
                self.assertEqual(pages.count('p4'), 1)  # its pages once
                slack_source.READ_NOW.clear()

    def test_the_asked_conversation_s_own_set_aside_first_read_carries_on_where_it_was(self):
        state = self.store.checkpoint('work-slack')
        state['channels'][1].update(due=self.now - 9 * DAY, threads=[], last_scan=None)
        self.store.commit_page('work-slack', state, [])
        slack = Paged(self.now)
        self.sync(slack)  # its first page
        self.app.action('slack_read', {'channel': '#general'})
        self.sync(slack)  # general's quick read first
        self.ask()
        for _ in range(8):
            self.sync(slack)
        self.assertEqual([p.get('cursor') for m, p in slack.calls if p['channel'] == 'C0HALVORS1' and float(p['oldest']) < self.now - DAY],
                         [None, 'p1', 'p2', 'p3', 'p4'])

    def test_a_first_import_s_threads_still_wait_for_their_turn(self):
        state = self.store.checkpoint('work-slack')
        state['channels'][1]['threads_waiting'] = True
        self.store.commit_page('work-slack', state, [])
        self.ask()
        self.sync(Paged(self.now))
        self.assertEqual(self.ask()['status'], 'read')
        self.assertTrue(self.channel()['threads_waiting'])

    def test_a_conversation_they_left_meanwhile_is_let_go(self):
        slack = Paged(self.now)
        self.sync(slack)
        self.ask()
        self.sync(slack)
        state = self.store.checkpoint('work-slack')
        state['channels'] = state['channels'][1:]
        self.store.commit_page('work-slack', state, [])
        self.ask()
        self.sync(slack)
        self.assertNotIn('set_aside', self.store.checkpoint('work-slack'))


class NotConnected(Base):
    accounts = [MAIL]

    def test_no_slack_means_one_plain_tap_to_connect_it(self):
        out = self.app.action('slack_read', {'channel': '#proj-halvorsen'})
        self.assertEqual((out['status'], out['connect']), ('not_connected', 'slack'))
        self.assertIn('Never the browser', out['note'])


class Blocker(Base):
    accounts = [MAIL]

    def card(self, sid):
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
            self.store.card_views(db, [row])
        return row

    def start(self, n=1):
        self.store.commit_page('work-gmail', {}, [{
            'account_id': 'work-gmail', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': '2026-11-08T15:00:00+00:00',
            'title': 'Revised homepage proposal', 'body': 'Could we see the revised homepage by Tuesday?',
            'metadata': {'from': 'Jonas <jonas@halvorsen.example>', 'thread_id': f't{n}'}, 'deleted': False}])
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (f'm{n}',)).fetchone()['id']
        sid = self.app.action('suggest', {'dedupe_key': 'halvorsen:handoff' + ('' if n == 1 else str(n)), 'title': 'Hand the Halvorsen homepage to Leo',
                                          'body': 'Leo has **two directions** ready.', 'event_ids': [event]})['id']
        self.store.decide(sid, 'accept', '', 'click-' + sid, 'dashboard')
        sent = []
        self.app.preparation_step(lambda req: sent.append(req) or {'status': 'admitted'})
        with self.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()['job_id']
        return sid, job, sent[-1]['message']

    def test_a_run_that_needs_slack_offers_connect_slack_and_never_a_setting(self):
        sid, job, message = self.start()
        self.assertIn('connect=<that source', message)
        self.assertIn("This Machine's own setup is never their step", message)
        self.assertNotIn('assistant_signals slack_read', message)  # no Slack here: nothing to read it with
        for wrong in ('gateway', 'Slack!', 3):
            with self.assertRaisesRegex(ValueError, 'connect'):
                self.store.preparation_blocked(sid, job, "Slack isn't connected.", connect=wrong)
        with self.assertRaisesRegex(ValueError, 'one of them'):
            self.store.preparation_blocked(sid, job, "Slack isn't connected.", connect='slack', move_to='personal')
        with self.assertRaisesRegex(ValueError, 'gmail is connected already'):
            self.store.preparation_blocked(sid, job, 'The mailbox is off.', connect='gmail')
        self.app.action('preparation_blocked', {'suggestion_id': sid, 'job_id': job, 'connect': 'slack', 'questions': [],
                                                'reason': "Slack isn't connected, so I can't read Leo's reply. Connect it and I'll pick this up."})
        card = self.card(sid)
        self.assertEqual((card['preparation_status'], card['preparation_connect']), ('blocked', 'slack'))
        self.assertEqual(self.store.resume_connected(), [])  # still not connected: it waits
        self.assertEqual(self.card(sid)['preparation_status'], 'blocked')
        self.store.accounts = self.app.config['accounts'] = [SLACK, MAIL]  # they connect Slack
        self.app.preparation_step(lambda req: {'status': 'admitted'})  # it carries on by itself: no Try again to find
        card = self.card(sid)
        self.assertNotEqual(card['preparation_status'], 'blocked')
        self.assertIsNone(card['preparation_connect'])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT source FROM decisions WHERE suggestion_id=? AND choice='retry'", (sid,)).fetchone()['source'], 'connected')
        self.assertEqual(self.store.resume_connected(), [])  # once


class Connected(Blocker):
    accounts = [SLACK, MAIL]

    def test_a_run_with_slack_connected_reads_it_there(self):
        sid, job, message = self.start()
        self.assertIn('assistant_signals slack_read', message)
        self.assertIn('Never open Slack in the browser', message)
        with self.assertRaisesRegex(ValueError, 'slack is connected already.*slack_read.*never the browser'):
            self.store.preparation_blocked(sid, job, "Slack isn't connected.", connect='slack')

    test_a_run_that_needs_slack_offers_connect_slack_and_never_a_setting = None


class TwoReads(Blocker):
    """A run asked for two group DMs with teammates before it wrote anything (so it wouldn't redo their work), slept one
    read's time, found both still reading and stopped: "paste any update here", and the to-do showed Stuck. Slack reads
    one conversation every few minutes, asked ones first, so two take two reads. Now the wait counts them, a blocker
    while they are still coming is refused, and one that stands anyway carries on by itself once they are in."""
    accounts = [SLACK, MAIL]
    GROUPS = ('G0TEAMA001', 'G0TEAMB002')
    test_a_run_that_needs_slack_offers_connect_slack_and_never_a_setting = None

    def setUp(self):
        super().setUp()
        now = time.time()
        self.store.commit_page('work-slack', {
            'mode': 'incremental', 'phase': 'scan', 'index': 0, 'after': f'{now - 7 * DAY:.6f}', 'next_discovery': now + DAY,
            'titles_named': True, 'channels': [
                {'id': g, 'name': 'mpdm-team-' + g[-1], 'type': 'group', 'threads': [], 'last_scan': f'{now - DAY:.6f}',
                 'due': now + DAY, 'next_full': now + DAY} for g in self.GROUPS]}, [])
        self.slack = Fake({g: [{'type': 'message', 'ts': f'{now - 30:.6f}', 'user': 'U0SAM00002', 'text': 'On it, replying today.'}]
                           for g in self.GROUPS})

    def read(self, job, channel):
        return self.app.action('slack_read', {'channel': channel, 'job_id': job})

    def block(self, sid, job, reason='I need the price they agreed on.'):
        return self.app.action('preparation_blocked', {'suggestion_id': sid, 'job_id': job, 'reason': reason, 'questions': []})

    def earlier(self, job, seconds, column='slack_wait_at'):
        """Move a run's kept Slack clock back, as if that much time had passed."""
        with self.store.connect() as db:
            db.execute(f'UPDATE preparation_runs SET {column}={column}-? WHERE job_id=?', (seconds, job))

    def resume_pending(self, job):
        with self.store.connect() as db:
            return db.execute('SELECT slack_resume_at FROM preparation_runs WHERE job_id=?', (job,)).fetchone()[0] is not None

    def restarted(self):
        """The app restarts: what it kept in memory (Slack's asks, the old per-run dicts) is gone; the database stays."""
        slack_source.READ_NOW.clear(); slack_source.READ_THREADS.clear()
        self.app = object.__new__(machine_main.App); self.app.store = self.store; self.app.config = self.store.config

    def test_the_wait_counts_the_reads_still_to_come(self):
        sid, job, _ = self.start()
        first, second = self.read(job, self.GROUPS[0]), self.read(job, self.GROUPS[1])
        self.assertEqual((first['status'], second['status']), ('reading', 'reading'))
        self.assertIn('2 asked', second['note'])
        self.assertIn('never a blocker', second['note'])
        self.assertEqual(slack_source.slack_read_wait({'slack_read_seconds': 65}, SLACK, 2), 2 * 65 + slack_source.READ_WAIT_MARGIN)

    def test_reads_still_coming_are_a_wait_never_a_blocker(self):
        sid, job, _ = self.start()
        for g in self.GROUPS:
            self.assertEqual(self.read(job, g)['status'], 'reading')
        with self.assertRaisesRegex(ValueError, r'Not recorded: Slack is still reading mpdm-team-1, mpdm-team-2.*never a question for the owner: end your turn now'):
            self.block(sid, job, 'I still could not read the team discussion; paste any update here.')
        self.assertNotEqual(self.card(sid)['preparation_status'], 'blocked')
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)  # one read: the first group
        with self.assertRaisesRegex(ValueError, r'still reading mpdm-team-2 for'):
            self.block(sid, job)
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)  # the second, ahead of anything due
        self.assertEqual([p['channel'] for _, p in self.slack.calls], list(self.GROUPS))
        self.assertEqual([self.read(job, g)['status'] for g in self.GROUPS], ['read', 'read'])
        self.assertEqual(self.block(sid, job)['status'], 'blocked')  # a real blocker, once nothing is coming
        self.assertFalse(self.resume_pending(job))  # and no resume for it, though its reads had it wait before

    def ended(self, sid, job, status='ok'):
        """The run ends its turn; the worker's next status check."""
        self.app.preparation_step(lambda req: {'status': status})
        return self.card(sid)

    def continued(self, sid, job):
        """The run that carries on: its job id, session, and the step it was given."""
        sent = []
        self.app.preparation_step(lambda req: sent.append(req) or {'status': 'admitted'})
        with self.store.connect() as db:
            prep = db.execute('SELECT job_id,session_job_id,retries_spent,auto_retries FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
        return dict(prep), (sent[-1].get('message') or '') if sent else ''

    def test_a_run_ends_its_turn_for_its_reads_and_carries_on_in_its_session_once_they_are_in(self):
        """No waiting in the call and no asking again: the run ends its turn, the to-do stays Preparing (never Stuck, never
        a retry spent), and the run carries on by itself in the same session once Slack has read them."""
        sid, job, _ = self.start()
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET retries_spent=1 WHERE job_id=?', (job,))
        for g in self.GROUPS:
            self.assertIn('end your turn', self.read(job, g)['note'])
        card = self.ended(sid, job)
        self.assertNotIn(card['preparation_status'], ('blocked', 'queued'))  # no "ended without a result", no retry
        self.assertIsNone(card['preparation_error'])
        self.assertEqual(self.app.resume_slack_reads(), [])  # still coming
        self.earlier(job, 3600, 'slack_resume_at')
        with self.store.connect() as db:  # an hour later: past the run's own deadline, still waiting for its reads
            db.execute('UPDATE preparations SET started_at=? WHERE job_id=?', ('2000-01-01T00:00:00+00:00', job))
        self.assertNotEqual(self.ended(sid, job, 'unavailable')['preparation_status'], 'blocked')
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack); machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        self.assertEqual(self.app.resume_slack_reads(), [sid])
        prep, message = self.continued(sid, job)
        self.assertNotEqual(prep['job_id'], job)
        self.assertEqual((prep['session_job_id'], prep['retries_spent'], prep['auto_retries']), (job, 1, 0))  # same session, same budget
        self.assertIn('Slack has read the conversations this run waited for', message)
        self.assertEqual([self.read(prep['job_id'], g)['status'] for g in self.GROUPS], ['read', 'read'])
        self.assertEqual(self.app.resume_slack_reads(), [])  # once
        self.assertFalse(self.resume_pending(job))

    def test_a_run_still_in_its_turn_is_never_started_again(self):
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        self.assertEqual(self.app.resume_slack_reads(), [])  # it may read it itself
        self.assertEqual(self.read(job, self.GROUPS[0])['status'], 'read')
        self.assertEqual(self.store.prepare(sid, 'Ready: the team replies today.', job)['status'], 'prepared')
        self.ended(sid, job)
        self.assertEqual(self.app.resume_slack_reads(), [])  # saved meanwhile: nothing to carry on
        self.assertFalse(self.resume_pending(job))

    def test_reads_that_never_came_let_an_ended_run_carry_on_without_them(self):
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        self.ended(sid, job)
        self.earlier(job, app_sync.RESUME_SLACK_MAX, 'slack_resume_at')
        self.assertEqual(self.app.resume_slack_reads(), [sid])
        _, message = self.continued(sid, job)
        self.assertIn("didn't read the conversations this run waited for in time", message)

    def test_reads_that_never_come_never_keep_a_to_do_preparing_for_good(self):
        """Told its reads never came, the next run asks again for the same conversation: it is told to carry on and say so,
        never to end its turn, so the to-do ends with a result or a blocker instead of a new 2-hour wait each time."""
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        self.ended(sid, job)
        self.earlier(job, app_sync.RESUME_SLACK_MAX, 'slack_resume_at')
        self.assertEqual(self.app.resume_slack_reads(), [sid])
        prep, _ = self.continued(sid, job)
        answer = self.read(prep['job_id'], self.GROUPS[0])
        self.assertTrue(answer['waited_out'])
        self.assertIn("say plainly that you couldn't read this conversation", answer['note'])
        self.assertNotIn('end your turn:', answer['note'])
        self.assertFalse(self.resume_pending(prep['job_id']))  # not parked
        self.assertEqual(self.block(sid, prep['job_id'], "Slack didn't let me read the team discussion in time.")['status'], 'blocked')
        self.assertEqual(self.card(sid)['preparation_status'], 'blocked')

    def test_carry_ons_are_capped_per_conversation(self):
        """Reads that land, then a restart that forgets the ask, then the same again: after SLACK_CARRY_ONS carry-ons
        its runs no longer end their turn for that conversation, so the cycle ends. A conversation the to-do never
        asked for still gets its one wait: nothing said it wasn't read in time."""
        sid, job = self.capped()
        answer = self.read(job, self.GROUPS[0])
        self.assertTrue(answer.get('waited_out'), answer)
        self.assertFalse(self.resume_pending(job))
        first = self.read(job, self.GROUPS[1])  # asked for the first time
        self.assertNotIn('waited_out', first)
        self.assertIn('end your turn', first['note'])
        self.assertTrue(self.resume_pending(job))  # carries on once it is read
        with self.assertRaisesRegex(ValueError, 'Not recorded: Slack is still reading'):
            self.block(sid, job)  # a wait, not a blocker, within its 15 minutes

    def test_reads_that_never_came_leave_a_new_conversation_its_wait(self):
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        self.ended(sid, job)
        self.earlier(job, app_sync.RESUME_SLACK_MAX, 'slack_resume_at')
        self.assertEqual(self.app.resume_slack_reads(), [sid])
        job = self.continued(sid, job)[0]['job_id']
        self.assertTrue(self.read(job, self.GROUPS[0])['waited_out'])
        self.assertNotIn('waited_out', self.read(job, self.GROUPS[1]))
        self.assertTrue(self.resume_pending(job))

    def capped(self):
        """A to-do carried on SLACK_CARRY_ONS times for the first group's reads, each landed: (its id, the newest run)."""
        sid, job, _ = self.start()
        for _ in range(preparation_state.SLACK_CARRY_ONS):
            self.assertIn('end your turn', self.read(job, self.GROUPS[0])['note'])
            self.ended(sid, job)
            machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
            self.assertEqual(self.app.resume_slack_reads(), [sid])
            job = self.continued(sid, job)[0]['job_id']
            self.restarted()  # the ask is forgotten: the same conversation is asked anew
            for g in self.GROUPS:  # the fake has a fresh message there each time
                self.slack.messages[g] = [{'type': 'message', 'ts': f'{time.time():.6f}', 'user': 'U0SAM00002', 'text': 'Still on it.'}]
        return sid, job

    def test_a_restart_keeps_a_run_that_waits_for_its_reads(self):
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        self.ended(sid, job)
        self.restarted()
        self.assertEqual(self.app.resume_slack_reads(), [])
        self.assertIn(('work-slack', self.GROUPS[0]), slack_source.READ_NOW)  # asked for again
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        self.restarted()
        self.assertEqual(self.app.resume_slack_reads(), [sid])


    def test_a_blocker_after_the_long_wait_carries_on_by_itself_once_the_reads_are_in(self):
        sid, job, _ = self.start()
        for g in self.GROUPS:
            self.read(job, g)
        self.earlier(job, app_sync.RUN_READ_WAIT + 1)
        self.assertEqual(self.block(sid, job)['status'], 'blocked')  # waited long enough: it may stand
        self.app.preparation_step(lambda req: {'status': 'admitted'})
        self.assertEqual(self.card(sid)['preparation_status'], 'blocked')  # still coming: it waits
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack); machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        self.app.preparation_step(lambda req: {'status': 'admitted'})  # both in: no Try again to find
        self.assertNotEqual(self.card(sid)['preparation_status'], 'blocked')
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT source FROM decisions WHERE suggestion_id=? AND choice='retry'", (sid,)).fetchone()['source'], 'slack_read')
        self.assertEqual(self.app.resume_slack_reads(), [])  # once
        self.assertFalse(self.resume_pending(job))

    def wait_capped(self, job, channel):
        """A slack_read with an older plugin's 240 s wait: answered at once; its answer."""
        started = time.monotonic()
        answer = self.app.action('slack_read', {'channel': channel, 'job_id': job, '_wait': 240})
        self.assertLess(time.monotonic() - started, 2)
        return answer

    def test_the_wait_stops_at_the_run_s_share_and_then_says_to_record_the_blocker(self):
        """A run asked slack_read again and again, each call waiting four minutes, until the run's own 20 minutes ran out:
        it was cut off and started over. The call never waits past RUN_READ_WAIT after the first ask, and from then on
        'reading' says to record the blocker, which carries on by itself once the reads are in."""
        sid, job, _ = self.start()
        self.assertEqual(self.read(job, self.GROUPS[0])['status'], 'reading')
        self.earlier(job, app_sync.RUN_READ_WAIT + 1)  # 0.2 s of its share left
        late = self.wait_capped(job, self.GROUPS[0])
        self.assertEqual(late['status'], 'reading')
        self.assertTrue(late['waited_enough'])
        self.assertIn('record the blocker now with preparation_blocked', late['note'])
        self.assertIn('within 2 hours; after that it waits for Try again', late['note'])
        self.assertNotIn('keep waiting', late['note'])
        for plugin_wait in (240, None):  # past its share: answered at once, with or without the plugin's wait
            started = time.monotonic()
            again = self.app.action('slack_read', {'channel': self.GROUPS[0], 'job_id': job, **({'_wait': plugin_wait} if plugin_wait else {})})
            self.assertLess(time.monotonic() - started, 1)
            self.assertTrue(again['waited_enough'])
            self.assertNotIn('Sleep', again['note'])
        self.assertEqual(self.block(sid, job, 'Waiting for Slack to read the team discussion.')['status'], 'blocked')
        self.assertTrue(self.resume_pending(job))  # carries on by itself once read



    def test_a_later_ask_never_restarts_the_run_s_clock(self):
        """A read at minute 14, then a first ask for another conversation: the clock is still the run's own first ask."""
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        self.earlier(job, app_sync.RUN_READ_WAIT - 60)
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)  # the first is read at minute 14
        self.assertEqual(self.read(job, self.GROUPS[0])['status'], 'read')
        self.earlier(job, 60 + 1)
        later = self.wait_capped(job, self.GROUPS[1])  # asked only now, waits only the run's last 0.2 s
        self.assertTrue(later['waited_enough'])
        self.assertEqual(self.block(sid, job)['status'], 'blocked')  # no longer refused: the run's share is up
        self.assertTrue(self.resume_pending(job))

    def test_a_run_never_takes_another_run_s_ask_time_on_a_shared_conversation(self):
        first_sid, first, _ = self.start()
        self.read(first, self.GROUPS[0])
        self.earlier(first, app_sync.RUN_READ_WAIT + 1)  # the first run asked long ago
        with self.store.connect() as db:  # the shared ask is that old too
            db.execute('UPDATE preparation_runs SET slack_read_ids=? WHERE job_id=?',
                       (json.dumps([['work-slack', self.GROUPS[0], time.time() - app_sync.RUN_READ_WAIT - 1]]), first))
        for key in list(slack_source.READ_NOW):
            slack_source.READ_NOW[key] -= app_sync.RUN_READ_WAIT + 1
        second_sid, second, _ = self.start(2)
        answer = self.read(second, self.GROUPS[0])  # the same conversation, still to be read
        self.assertEqual(answer['status'], 'reading')
        self.assertNotIn('waited_enough', answer)  # its own clock just started
        self.assertIn('never a blocker', answer['note'])
        with self.assertRaisesRegex(ValueError, 'Not recorded: Slack is still reading'):
            self.block(second_sid, second)
        self.assertTrue(self.read(first, self.GROUPS[0])['waited_enough'])  # the first run's clock is its own too

    def test_a_read_that_lands_just_before_the_blocker_starts_the_run_again_at_once(self):
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        self.earlier(job, app_sync.RUN_READ_WAIT + 1)
        self.assertTrue(self.read(job, self.GROUPS[0])['waited_enough'])
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)  # read between that answer and the blocker
        self.assertEqual(self.block(sid, job, 'Waiting for Slack to read the team discussion.')['status'], 'blocked')
        self.assertTrue(self.resume_pending(job))  # told to stop waiting: the blocker waits for the reads either way
        self.assertEqual(self.app.resume_slack_reads(), [sid])  # already in: started again at once
        self.assertNotEqual(self.card(sid)['preparation_status'], 'blocked')

    def test_a_restart_mid_run_keeps_its_clock_and_its_resume(self):
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        self.earlier(job, app_sync.RUN_READ_WAIT + 1)
        self.restarted()  # no fresh 15 minutes after it
        self.assertTrue(self.wait_capped(job, self.GROUPS[0])['waited_enough'])
        self.assertEqual(self.block(sid, job)['status'], 'blocked')
        self.restarted()
        self.assertEqual(self.app.resume_slack_reads(), [])  # still coming: it waits, and asks for the read again
        self.assertIn(('work-slack', self.GROUPS[0]), slack_source.READ_NOW)
        machine_app_sync.sync_slack(self.store, {}, SLACK, self.slack)
        self.assertEqual(self.slack.calls[-1][1]['channel'], self.GROUPS[0])  # read first, though asked before the restart
        self.restarted()
        self.assertEqual(self.app.resume_slack_reads(), [sid])

    def test_reads_that_never_came_leave_try_again_to_the_owner(self):
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        self.earlier(job, app_sync.RUN_READ_WAIT + 1)
        self.assertEqual(self.block(sid, job)['status'], 'blocked')
        self.assertEqual(self.app.resume_slack_reads(), [])  # within its window: still waiting
        self.assertTrue(self.resume_pending(job))
        self.earlier(job, app_sync.RESUME_SLACK_MAX, 'slack_resume_at')
        self.assertEqual(self.app.resume_slack_reads(), [])  # given up: no run started on reads that never came
        self.assertFalse(self.resume_pending(job))
        self.assertEqual(self.card(sid)['preparation_status'], 'blocked')

    def test_a_refused_read_is_a_plain_blocker(self):
        class Refusing(Fake):
            def get(self, method, params=None):
                raise sources.SourceError('slack_not_in_channel:' + method)
        sid, job, _ = self.start()
        self.read(job, self.GROUPS[0])
        machine_app_sync.sync_slack(self.store, {}, SLACK, Refusing({}))
        self.assertEqual(self.read(job, self.GROUPS[0])['status'], 'cannot_read')
        self.assertEqual(self.block(sid, job, "Slack wouldn't let me read the team's group message, so paste its latest update here.")['status'], 'blocked')


if __name__ == '__main__':
    unittest.main()
