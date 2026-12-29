"""Already handled elsewhere (2026-11-09): "Inform Sam about covering support chat tomorrow" came up as a prepared
handoff although the owner had asked Sam an hour before, in the group DM with the requester, and Sam had said yes.
That group DM rests hours between Slack reads, the checks only looked at the requester, and the run saved its handoff
while saying the Slack refresh was still pending. Now the conversations with everyone involved (requester and target,
group DMs too) are read first and checked, and a to-do newer messages show done closes by itself. Made-up names, no
live calls."""
import json
import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import test_ux as ux
from pinned import pinned
from seams import patch_everywhere  # noqa: E402
from machine.engine import finish, kinds
from machine.sources import slack as slack_source  # noqa: E402
from machine import model_reply  # noqa: E402
from machine.app import action_runs, handled_check  # noqa: E402
from machine.store import todo_moves  # noqa: E402
import datetime as dt
from machine.graph import core as graph
import machine.main as machine_main
from machine.app import sync as app_sync
import timeutil
import machine.config as machine_config
from machine.runs import result_files
from machine.runs import preparation_state

SLACK = {'id': 'work-slack', 'service': 'slack', 'transport': 'maton', 'user_id': 'U0RILEY001', 'slack_host': 'studio.slack.com',
         'boundary': 'work:Studio'}
MONDAY = '2026-11-09T10:30:00+00:00'
DM = {'id': 'D0ANA00001', 'name': 'DM U0ANA00001', 'type': 'dm'}
TRIO = {'id': 'G0TRIO0001', 'name': 'mpdm-riley--sam--ana-1', 'type': 'group'}
OTHER = {'id': 'G0OTHER001', 'name': 'mpdm-riley--lee-1', 'type': 'group'}


def ts(stamp):
    return f"{dt.datetime.fromisoformat(stamp).timestamp():.6f}"


def message(channel, user, stamp, text):
    return slack_source.slack_event(SLACK, channel, {'type': 'message', 'ts': ts(stamp), 'user': user, 'text': text})


class HandledElsewhere(unittest.TestCase):
    def setUp(self):
        slack_source.READ_NOW.clear()
        self.addCleanup(slack_source.READ_NOW.clear)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.clock = patch_everywhere(timeutil, 'now', return_value=MONDAY)
        self.clock.start()
        self.addCleanup(lambda: self.clock.stop())
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite', protect=True)  # sealed, as on every Machine
        self.store.owner_user_ids = {'U0RILEY001'}
        with self.store.connect() as db:
            graph.ensure(db)
            for uid, name in (('U0ANA00001', 'Ana Ortiz'), ('U0SAM00001', 'Sam Reyes'), ('U0LEE00001', 'Lee Park')):
                db.execute('INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)',
                           ('slack:' + uid, name, name.split()[0].lower() + '@studio.example', MONDAY))
        self.read_at = time.time() - 6 * 3600  # the group DM was last read hours ago
        self.commit([
            message(TRIO, 'U0SAM00001', '2026-11-06T10:00:00+00:00', 'Which customer was that again?'),
            message(TRIO, 'U0ANA00001', '2026-11-06T10:05:00+00:00', 'The one from Friday.'),
            message(OTHER, 'U0LEE00001', '2026-11-06T11:00:00+00:00', 'Lunch?'),
            message(DM, 'U0ANA00001', '2026-11-09T08:50:00+00:00', 'Tomorrow I will be off for the funeral.'),
            message(DM, 'U0RILEY001', '2026-11-09T08:55:00+00:00', 'Of course. Let me inform Sam too, as he will take over chat.')])
        self.ask = self.event('U0RILEY001', DM)

    def state(self, trio_scan):
        channels = []
        for c, scan in ((DM, time.time() - 60), (TRIO, trio_scan), (OTHER, trio_scan)):
            channels.append({**c, 'threads': [], 'last_scan': f'{scan:.6f}', 'due': time.time() + 6 * 3600, 'next_full': time.time() + 86400})
        return {'mode': 'incremental', 'phase': 'scan', 'index': 0, 'after': f'{time.time() - 7 * 86400:.6f}',
                'next_discovery': time.time() + 86400, 'titles_named': True, 'channels': channels}

    def commit(self, events, trio_scan=None):
        self.store.commit_page('work-slack', self.state(trio_scan or self.read_at), events)
        with self.store.connect() as db:
            graph.build(db, {'accounts': [SLACK]}, timeutil.now())

    def slack_reads(self):
        """Slack's next turn read the group DM: the owner asked Sam there, and Sam said yes."""
        self.commit([message(TRIO, 'U0RILEY001', '2026-11-09T08:56:00+00:00', 'Ana is off tomorrow. Can you take over chat, Sam?'),
                     message(TRIO, 'U0SAM00001', '2026-11-09T09:53:00+00:00', 'Yes, of course I can.'),
                     message(OTHER, 'U0LEE00001', '2026-11-09T09:10:00+00:00', 'Lunch today?')], trio_scan=time.time())
        return self.event('U0SAM00001', TRIO, latest=True)

    def event(self, user, channel, latest=False):
        with self.store.connect() as db:
            rows = [r for r in db.execute("SELECT id,metadata FROM events ORDER BY occurred_at" + (' DESC' if latest else ''))
                    if json.loads(r['metadata']).get('user_id') == user and json.loads(r['metadata']).get('channel_id') == channel['id']]
        return rows[0]['id']

    def app(self):
        app = object.__new__(machine_main.App)
        app.store = self.store
        app.config = {'accounts': [SLACK], 'digest_at': '08:30', 'review_worker': {'enabled': True}, 'prepare_ahead': False,
                      'draft_before_slack': False,  # the hold itself, as for a draft made ahead; shown first: tests/test_draft_first.py
                      'openclaw_config': str(Path(self.tmp.name) / 'no-openclaw.json')}  # no model here: never a live turn
        return app

    def asked(self):
        return {channel for (_, channel) in slack_source.READ_NOW}

    # who and where

    def test_the_group_dm_with_requester_and_target_comes_first(self):
        app = self.app()
        with self.store.connect() as db:
            people = app.handled_people(db, [self.ask], 'inform Sam about covering support chat')
            found = handled_check.shared_conversations(db, people, app.slack_channels())
        self.assertEqual(len(people), 2)  # Ana (the DM), Sam (named)
        self.assertEqual(found[0][1:], ('G0TRIO0001', 2))
        self.assertNotIn('G0OTHER001', [c for _, c, _ in found])

    # a due promise

    def promise(self):
        pid = self.app().action('promise', {'direction': 'mine', 'event_id': self.ask, 'who': 'Ana Ortiz',
                                             'what': 'inform Sam about covering support chat on Tuesday', 'due': '2026-11-10'})['id']
        with self.store.connect() as db:
            db.execute('UPDATE promises SET check_at=? WHERE id=?', ('2026-11-09T09:00:00+00:00', pid))
        return pid

    def test_a_due_promise_waits_for_the_group_dm_and_closes_kept_on_the_yes(self):
        pid = self.promise()
        prompts = []
        app = self.app()
        app.promise_check_model = lambda config, text: (prompts.append(text), json.dumps(
            [{'promise': pid, 'state': 'kept', 'event_id': yes, 'reason': 'Sam said yes in the group chat'}]))[1]
        app.promise_step()
        self.assertEqual(self.asked(), {'G0TRIO0001'})  # the group DM is read first
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM promises WHERE id=?', (pid,)).fetchone()[0], 'open')
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)  # no to-do meanwhile
        yes = self.slack_reads()
        app.promise_step()
        self.assertIn('Yes, of course I can.', prompts[0])
        self.assertNotIn('Lunch today?', prompts[0])
        with self.store.connect() as db:
            self.assertEqual(tuple(db.execute('SELECT status,note FROM promises WHERE id=?', (pid,)).fetchone()), ('kept', 'Sam said yes in the group chat'))
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)

    def test_a_read_that_never_comes_holds_the_promise_only_for_a_while(self):
        pid = self.promise()
        app = self.app()
        app.promise_check_model = lambda config, text: '[]'
        app.promise_step()
        app._handled_waits = {k: v - handled_check.HOLD_SECONDS - 1 for k, v in app._handled_waits.items()}
        app.promise_step()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM promises WHERE id=?', (pid,)).fetchone()[0], 'carded')

    # a to-do's run, before its handoff is saved

    def card(self):
        return self.store.suggest('work:cover-chat', 'Inform Sam about covering support chat', 'Ana is off.', [self.ask])['id']

    HANDOFF = [{'kind': 'handoff', 'to_email': 'sam@studio.example', 'to_name': 'Sam Reyes', 'body': 'Ana is off tomorrow. Can you cover chat?'}]

    def test_a_run_waits_for_slack_then_reads_the_yes_and_the_to_do_closes_by_itself(self):
        sid, app = self.card(), self.app()
        wait = app.handled_gate(sid, 'job1', self.HANDOFF)
        self.assertIsInstance(wait, handled_check.Hold)
        self.assertIn('mpdm-riley--sam--ana-1', wait.pending)
        yes = self.slack_reads()
        found = app.handled_gate(sid, 'job1', self.HANDOFF)
        self.assertIn(f'event {yes}', found)
        self.assertIn('already_done', found)
        self.assertIsNone(app.handled_gate(sid, 'job1', self.HANDOFF))  # named once: saving again as it is goes through
        self.assertTrue(app.handled_close(sid, 'job1', 'Sam already said yes in the group chat on Monday.'))
        with self.store.connect() as db:
            row = db.execute('SELECT status,undo_until FROM suggestions WHERE id=?', (sid,)).fetchone()
            decision = db.execute("SELECT source,feedback FROM decisions WHERE suggestion_id=? AND choice='complete'", (sid,)).fetchone()
        self.assertEqual(row['status'], 'completed')
        self.assertTrue(row['undo_until'])
        self.assertEqual(tuple(decision), ('handled', 'Sam already said yes in the group chat on Monday.'))
        with self.store.connect() as db:
            lines = [i['text'] for i in app.card_chat_service(db, sid)[0] if i['kind'] == 'event']
        self.assertIn('Closed by itself: Sam already said yes in the group chat on Monday.', lines)

    def test_slack_reads_while_the_run_works_so_its_save_is_not_held(self):
        sid, app = self.card(), self.app()
        app.handled_ask(sid, 'job1')  # as the run starts
        self.assertEqual(self.asked(), {'G0TRIO0001'})
        yes = self.slack_reads()  # its turn comes while the run works
        slack_source.READ_NOW.clear()
        found = app.handled_gate(sid, 'job1', self.HANDOFF)
        self.assertNotIsInstance(found, handled_check.Hold)
        self.assertIn(f'event {yes}', found)  # the run hasn't seen that answer: it still reads it first
        self.assertEqual(self.asked(), set())

    def test_a_read_since_the_start_counts_only_for_a_run_that_is_not_long(self):
        for since, held in ((500, False), (1000, True)):
            sid, app = self.card(), self.app()
            app.handled_ask(sid, 'job1')
            app._handled_waits['start:job:job1'] -= since
            self.commit([], trio_scan=time.time() - since + 30)  # read right after the start, over SLACK_FRESH ago
            self.assertEqual(isinstance(app.handled_gate(sid, 'job1', self.HANDOFF), handled_check.Hold), held, since)

    def test_a_save_is_not_sent_back_for_messages_the_run_has_whole(self):
        sid, app = self.card(), self.app()
        yes = self.slack_reads()
        both = [self.event('U0RILEY001', TRIO, latest=True), yes]
        app.handled_told('job1', both)  # in its start
        self.assertIsNone(app.handled_gate(sid, 'job1', self.HANDOFF))
        self.assertTrue(app.handled_close(sid, 'job1', 'Sam already said yes in the group chat on Monday.'))  # done that way still closes
        app.run_reads.mark('job2', [{'id': i, 'version': 1} for i in both])  # it read them itself
        self.assertIsNone(app.handled_gate(sid, 'job2', self.HANDOFF))
        self.assertIn(f'event {yes}', app.handled_gate(sid, 'job3', self.HANDOFF))  # another run still reads them first

    def test_an_answer_in_the_source_s_own_old_thread_is_read_before_the_save(self):
        """The to-do comes from a three-day-old thread and the owner answered in it after the conversation's last read: no
        page of the conversation shows that, only the thread's own read."""
        stamp = time.time()
        self.clock.stop()
        self.clock = patch_everywhere(timeutil, 'now', side_effect=lambda: dt.datetime.now(dt.timezone.utc).isoformat())
        self.clock.start()
        root, ask, answer, busy, other = (f'{stamp - hours * 3600:.6f}' for hours in (72, 70, 2, 5, 1))

        def raw(user, at, text, **more):
            return {'type': 'message', 'ts': at, 'user': user, 'text': text, **more}
        first = raw('U0SAM00001', root, 'Support planning', reply_count=2, latest_reply=answer)
        asked = raw('U0ANA00001', ask, 'Can you ask Sam to cover chat?', thread_ts=root)
        answered = raw('U0RILEY001', answer, 'Asked Sam, he covers it.', thread_ts=root)
        newer = raw('U0LEE00001', busy, 'Lunch', reply_count=1, latest_reply=other)
        noise = raw('U0LEE00001', other, 'Pizza', thread_ts=busy)
        for account in (SLACK, {**SLACK, 'fair_incremental': True}):
            for source, channel in ((ask, TRIO), (root, TRIO), (ask, {**TRIO, 'type': 'channel', 'name': 'support'})):
                with self.subTest(fair='fair_incremental' in account, root=source == root, type=channel['type']):
                    slack_source.READ_NOW.clear()
                    calls = []

                    class Slack:
                        def profile(self):
                            pass

                        def get(self, method, params=None):
                            calls.append((method, params.get('channel'), params.get('ts'), params.get('oldest')))
                            found = {root: [first, asked, answered], busy: [newer, noise]}.get(params.get('ts'), [newer]) if params['channel'] == channel['id'] else []
                            return {'ok': True, 'messages': [m for m in found if m['ts'] in (params.get('ts'),) or m['ts'] >= params['oldest']],
                                    'has_more': False, 'response_metadata': {'next_cursor': ''}}
                    state = self.state(stamp - 4 * 3600)
                    state['channels'][1] = {**state['channels'][1], **channel, 'threads': [root]}
                    with self.store.connect() as db:
                        db.execute("DELETE FROM events WHERE json_extract(metadata,'$.channel_id')=?", (channel['id'],))
                    self.store.commit_page('work-slack', state, [slack_source.slack_event(SLACK, channel, m) for m in
                                                                 ({**first, 'reply_count': 1, 'latest_reply': ask}, asked)])
                    with self.store.connect() as db:
                        graph.build(db, {'accounts': [SLACK]}, timeutil.now())
                        event = db.execute('SELECT id FROM events WHERE source_id=?', (f"{channel['id']}:{source}",)).fetchone()[0]
                    app = self.app()
                    app.config['accounts'] = [account]
                    key = f"{source}{channel['type']}{len(account)}"
                    sid = self.store.suggest('work:cover-' + key, 'Inform Sam about covering support chat ' + key, 'Ana is off.', [event])['id']
                    self.assertIn(('#' if channel['type'] == 'channel' else '') + channel['name'], app.handled_gate(sid, 'job' + key, self.HANDOFF).pending)
                    for _ in range(12):
                        if not app_sync.sync_slack(self.store, {}, account, Slack())['more']:
                            break
                    self.assertIn(('conversations.replies', channel['id'], root, source), calls)
                    found = app.handled_gate(sid, 'job' + key, self.HANDOFF)
                    with self.store.connect() as db:
                        said = db.execute('SELECT id FROM events WHERE source_id=?', (f"{channel['id']}:{answer}",)).fetchone()[0]
                    self.assertIn(f'event {said}:', found or '')
                    kept = next(c for c in self.store.checkpoint('work-slack')['channels'] if c['id'] == channel['id'])
                    self.assertIn(root, kept['threads'])

    def test_a_run_s_own_slack_read_has_its_to_do_s_thread_too(self):
        """slack_read in the run of a to-do from that thread; another to-do's run reads only what is new."""
        reply = {'type': 'message', 'ts': ts('2026-11-06T11:30:00+00:00'), 'user': 'U0LEE00001', 'text': 'Well?', 'thread_ts': ts('2026-11-06T11:00:00+00:00')}
        self.commit([slack_source.slack_event(SLACK, OTHER, reply)])
        app = self.app()
        for event, named in ((self.event('U0LEE00001', OTHER, latest=True), {reply['thread_ts']}), (self.ask, set())):
            sid, job = self.store.suggest(f'work:thread-{event}', f'Answer Lee {event}', 'They asked.', [event])['id'], f'job{event}'.ljust(32, '0')
            with self.store.connect() as db:
                db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,'d',?,'running',?,?)",
                           (sid, job, MONDAY, MONDAY))
            slack_source.READ_NOW.clear()
            slack_source.READ_THREADS.clear()
            self.assertEqual(app.action('slack_read', {'channel': OTHER['id'], 'job_id': job})['status'], 'reading')
            self.assertEqual(set(slack_source.slack_read_threads('work-slack', OTHER['id'])), named)

    # a run's save held for Slack's reads (2026-11-30: under Code Mode a save that waited in the call cost a model turn
    # every few seconds, and a run that gave up lost its save)

    def running(self, app, key=''):
        """The to-do taken on and its run admitted, as preparation_step does; the run's job id."""
        sid = self.store.suggest('work:cover-chat' + key, 'Inform Sam about covering support chat', 'Ana is off.', [self.ask])['id']
        self.store.decide(sid, 'accept', '', 'click' + key, 'dashboard')
        app.preparation_step(lambda request: {'status': 'admitted'})
        with self.store.connect() as db:
            return sid, db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()[0]

    def team_app(self):
        app = self.app()
        app.fleet = type('Fleet', (), {'teammate': lambda self, item: True})()  # Sam is a teammate: a handoff goes to them
        app.handled_check_model = lambda config, text: (_ for _ in ()).throw(AssertionError('no model turn while reads wait'))
        return app

    def save(self, app, sid, job, **more):
        return app.action('prepare', {'suggestion_id': sid, 'job_id': job, 'body': 'Handoff to Sam ready.', 'outcome': 'needs_you',
                                      'needs': 'approve the handoff', 'next_actions': self.HANDOFF, '_wait': 240, **more})

    def row(self, sid, job):
        with self.store.connect() as db:
            prep = db.execute('SELECT job_id,status,error FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
            return {**dict(db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()),
                    'prep': prep['status'], 'prep_error': prep['error'], 'prep_job': prep['job_id'],
                    **dict(db.execute('SELECT held,held_at,held_end FROM preparation_runs WHERE job_id=?', (job,)).fetchone())}

    def test_the_save_is_held_at_once_and_shows_only_once_slack_read_the_conversations(self):
        app = self.team_app()
        sid, job = self.running(app)
        started = time.monotonic()
        held = self.save(app, sid, job)  # the plugin still lets it wait 240 s: it answers at once
        self.assertLess(time.monotonic() - started, 5)
        self.assertEqual(held['status'], 'held')
        self.assertIn('end your turn now', held['note'])
        self.assertTrue(finish.ends(kinds.KINDS['preparation'], json.dumps({'action': 'prepare'}), json.dumps(held)))  # our own engine does
        self.assertIn('mpdm-riley--sam--ana-1', held['note'])
        self.assertEqual(self.row(sid, job)['status'], 'accepted')  # not shown: still Preparing
        app.preparation_step(lambda request: {'status': 'ok'})  # the run ended its turn
        state = self.row(sid, job)
        self.assertEqual((state['status'], state['prep'], state['held_end']), ('accepted', 'running', None))  # no retry, nothing lost
        self.assertTrue(state['held'] and state['held_at'])
        self.assertEqual(app.held_run(), ['held'])  # Slack hasn't read them yet: it stays held
        self.assertEqual(self.row(sid, job)['status'], 'accepted')
        self.commit([], trio_scan=time.time())  # read, nothing new there
        self.assertEqual(app.held_run(), ['saved'])
        state = self.row(sid, job)
        self.assertEqual((state['status'], state['prep'], state['held'], state['held_end']), ('prepared', 'done', None, 'saved'))
        with self.store.connect() as db:
            action = json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (sid,)).fetchone()[0])
        self.assertIn('Ana is off tomorrow. Can you cover chat?', json.dumps(action))  # the run's own steps, as it saved them
        app.preparation_step(lambda request: {'status': 'ok'})
        self.assertEqual(self.row(sid, job)['prep'], 'done')

    def judged_meanwhile(self, state):
        app = self.team_app()
        sid, job = self.running(app)
        self.assertEqual(self.save(app, sid, job)['status'], 'held')
        yes = self.slack_reads()
        turns = []
        app.handled_check_model = lambda config, text: (turns.append(text), json.dumps(
            [{'todo': sid, 'state': state, 'event_id': yes, 'reason': 'Sam already said yes on Monday'}]))[1]
        self.assertEqual(app.held_run(), ['closed' if state == 'done' else 'handed_back'])
        self.assertEqual(len(turns), 1)
        self.assertIn('Yes, of course I can.', turns[0])
        app.handled_step()
        self.assertEqual(len(turns), 1)  # judged once: the shown to-do's check doesn't ask again
        return app, sid, job, yes

    def test_a_yes_that_came_meanwhile_closes_it_by_itself(self):
        _, sid, job, _ = self.judged_meanwhile('done')
        self.assertEqual(self.row(sid, job)['status'], 'completed')
        with self.store.connect() as db:
            last = todo_moves.history(db, sid)[-1]
        self.assertEqual((last['to'], last['reason']), ('completed', 'by_itself_handled'))

    def test_newer_messages_that_leave_it_open_go_back_to_the_run_never_its_stale_draft(self):
        """"I can't, ask Lee" leaves the handoff to Sam wrong: the run reads what came, as it did when it waited."""
        app, sid, job, yes = self.judged_meanwhile('open')
        state = self.row(sid, job)
        self.assertEqual((state['status'], state['held'], state['held_end']), ('accepted', None, 'handed_back'))  # not shown
        with self.store.connect() as db:
            prep = db.execute('SELECT job_id,status,session_job_id,decision_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
            step = db.execute("SELECT feedback FROM decisions WHERE id=? AND choice='continue'", (prep['decision_id'],)).fetchone()[0]
        self.assertNotEqual(prep['job_id'], job)
        self.assertEqual((prep['status'], prep['session_job_id']), ('queued', job))  # the same session carries on
        for private in (f'event {yes}', 'Sam', 'mpdm-'):  # the decision says where; who and which messages stay sealed
            self.assertNotIn(private, step)
        self.ended(job)
        sent = []
        app.preparation_step(lambda request: (sent.append(request.get('message') or ''), {'status': 'admitted'})[1])
        self.assertIn(f'event {yes}', sent[-1])  # the new run is told which messages to read
        self.save(app, sid, prep['job_id'])  # it read them and saves: not stopped to name them again
        self.assertEqual(self.row(sid, job)['status'], 'prepared')

    def test_a_save_handed_back_once_keeps_its_retries_and_then_lands(self):
        """A busy group DM: held, handed back, held again. The second release never hands back again with fresh retries:
        it lands, and what came since is the shown to-do's check (handled_step)."""
        app = self.team_app()
        sid, job = self.running(app)
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET retries_spent=1 WHERE job_id=?', (job,))
        self.assertEqual(self.save(app, sid, job)['status'], 'held')
        yes = self.slack_reads()
        app.handled_check_model = lambda config, text: json.dumps([{'todo': sid, 'state': 'open', 'event_id': yes, 'reason': 'not yet'}])
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            self.assertEqual(app.held_run(), ['handed_back'])
        with self.store.connect() as db:
            again = db.execute('SELECT job_id,retries_spent FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
        self.assertIn(f"held save handed back job={job} to={again['job_id']} times=1", '\n'.join(r.getMessage() for r in logs.records))
        self.assertEqual(again['retries_spent'], 1)  # not a fresh budget
        self.ended(job)
        app.preparation_step(lambda request: {'status': 'admitted'})
        self.read_at = time.time() - 6 * 3600
        self.commit([])  # the group DM rests again: the new run's save is held too
        self.assertEqual(self.save(app, sid, again['job_id'])['status'], 'held')
        self.commit([message(TRIO, 'U0SAM00001', '2026-11-09T10:10:00+00:00', 'Wait, which day again?')], trio_scan=time.time())
        turns = []
        app.handled_check_model = lambda config, text: (turns.append(text), json.dumps(
            [{'todo': sid, 'state': 'open', 'event_id': yes, 'reason': 'not yet'}]))[1]
        self.assertEqual(app.held_run(), ['saved'])  # lands instead of a second hand-back
        state = self.row(sid, again['job_id'])
        self.assertEqual((state['status'], state['prep'], state['prep_job'], state['held_end']), ('prepared', 'done', again['job_id'], 'saved'))

    def ended(self, job):
        """The old run's end, as the stale-run sweep records it (action_runs): the new run of its session may start."""
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=? WHERE job_id=?", (MONDAY, job))

    def test_a_restart_mid_wait_carries_on_from_the_database_and_never_saves_twice(self):
        app = self.team_app()
        sid, job = self.running(app)
        self.assertEqual(self.save(app, sid, job)['status'], 'held')
        app.preparation_step(lambda request: {'status': 'ok'})
        def held_ago(seconds):
            with self.store.connect() as db:
                db.execute('UPDATE preparation_runs SET held_at=? WHERE job_id=?',
                           ((dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=seconds)).isoformat(), job))
                return db.execute('SELECT held FROM preparation_runs WHERE job_id=?', (job,)).fetchone()[0]
        held_ago(60)
        self.assertEqual(self.team_app().held_run(), ['held'])  # a new process, nothing in memory: still waits for the reads
        self.assertEqual(self.row(sid, job)['status'], 'accepted')
        kept = held_ago(handled_check.HOLD_SECONDS + 5)  # held longer than reads are waited for: it goes on as it is
        self.assertEqual(self.team_app().held_run(), ['saved'])
        self.assertEqual(self.row(sid, job)['status'], 'prepared')
        with self.store.connect() as db:  # it stopped after the save, before the hold was ended: the same save once more
            db.execute('UPDATE preparation_runs SET held=?,held_end=NULL WHERE job_id=?', (kept, job))
            moves = len(todo_moves.history(db, sid))
        self.assertEqual(self.team_app().held_run(), ['saved'])
        with self.store.connect() as db:
            self.assertEqual(len(todo_moves.history(db, sid)), moves)  # not saved again
        self.assertIsNone(self.row(sid, job)['held'])

    def test_a_run_that_ended_its_turn_for_reads_and_then_saved_is_never_carried_on_over_its_held_save(self):
        """A run told 'reading' ends its turn and is carried on once the reads are in (resume_slack_reads). One that
        saved meanwhile has its save held: carried on, that save would end replaced and its work be done again."""
        app = self.team_app()
        sid, job = self.running(app)
        with self.store.connect() as db:
            preparation_state.park_slack_run(db, job, time.time())  # slack_read said 'reading' first
        self.assertEqual(self.save(app, sid, job)['status'], 'held')
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT slack_resume_at FROM preparation_runs WHERE job_id=?', (job,)).fetchone()[0])
            preparation_state.park_slack_run(db, job, time.time() - app_sync.RESUME_SLACK_MAX - 1)  # asked again after its save
        app.preparation_step(lambda request: {'status': 'ok'})  # the run ended its turn
        self.commit([], trio_scan=time.time())  # read, nothing new there
        self.assertEqual(app.resume_slack_reads(), [])  # not carried on over the held save
        self.assertEqual(app.held_run(), ['saved'])
        state = self.row(sid, job)
        self.assertEqual((state['status'], state['prep'], state['held_end']), ('prepared', 'done', 'saved'))
        self.assertEqual(app.resume_slack_reads(), [])  # done: nothing to carry on

    def test_a_held_save_a_newer_run_replaced_never_lands(self):
        app = self.team_app()
        sid, job = self.running(app)
        self.assertEqual(self.save(app, sid, job)['status'], 'held')
        self.store.decide(sid, 'other', 'Write it to Lee instead', 'note', 'dashboard')  # the owner's newer word: a new run
        self.slack_reads()
        self.assertEqual(app.held_run(), ['replaced'])
        self.assertEqual(self.row(sid, job)['status'], 'instructions')  # still Preparing, for the newer run
        self.assertEqual(self.row(sid, job)['held_end'], 'replaced')

    def ahead_and_ended(self, app):
        """A to-do prepared ahead whose save is held and whose run has ended its turn."""
        sid, job = self.running(app)
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET early=1 WHERE id=?', (sid,))
        self.assertEqual(self.save(app, sid, job)['status'], 'held')
        app.preparation_step(lambda request: {'status': 'ok'})
        return sid, job

    def test_a_run_that_only_waits_for_slack_is_not_asked_about_and_holds_no_place(self):
        app = self.team_app()
        app.config['preparation_concurrency'] = 1
        sid, job = self.ahead_and_ended(app)
        asked = []
        for _ in range(3):  # it was asked about, and logged as ended, every few seconds for as long as it waited
            app.preparation_step(lambda request: (asked.append(request['job_id']), {'status': 'lost'})[1])
        self.assertEqual(asked, [])
        self.assertEqual(self.row(sid, job)['prep'], 'running')  # still Preparing on its to-do
        with self.store.connect() as db:
            self.assertEqual(action_runs.active_work(db)['preparations'], [])  # a restart cuts nothing off
        other, second = self.running(app, '-2')  # the one place there is goes to other work
        self.assertEqual(self.row(other, second)['prep'], 'running')

    def test_a_run_that_waits_for_a_slack_read_ends_once(self):
        """Nothing saved yet, its turn ended for a read still to come: closed once. It was asked about and closed again
        every few seconds, each time with a later end, so its times were wrong too."""
        app = self.team_app()
        sid, job = self.running(app)
        with self.store.connect() as db:
            preparation_state.park_slack_run(db, job, time.time())
        asked, ended = [], []
        with patch.object(app, 'resume_slack_reads', return_value=[]), \
                patch.object(app, 'run_timed', side_effect=lambda job_id, status: ended.append(job_id)):  # the read is still to come
            for _ in range(4):
                app.preparation_step(lambda request: (asked.append(request['job_id']), {'status': 'ok'})[1])
        self.assertEqual((asked, ended), ([job], [job]))
        self.assertEqual(self.row(sid, job)['prep'], 'running')  # still Preparing on its to-do

    def test_the_owners_press_elsewhere_never_drops_a_held_save(self):
        """Work ahead makes room for what the owner asks for. A run that only waits has nothing to make room with: moved
        aside, its finished save was lost, and the runs after it, told in the session that it goes out by itself, saved nothing."""
        app = self.team_app()
        sid, job = self.ahead_and_ended(app)
        self.running(app, '-2')
        app.preparation_step(lambda request: {'status': 'admitted'})
        self.assertEqual(self.row(sid, job)['prep_job'], job)
        self.commit([], trio_scan=time.time())
        self.assertEqual(app.held_run(), ['saved'])
        self.assertEqual(self.row(sid, job)['status'], 'prepared')

    def test_a_run_after_a_lost_held_save_is_told_to_save_again(self):
        app = self.team_app()
        sid, job = self.running(app)
        self.assertEqual(self.save(app, sid, job)['status'], 'held')
        self.store.decide(sid, 'other', 'Write it to Lee instead', 'note', 'dashboard')
        self.ended(job)
        sent = []
        app.preparation_step(lambda request: (sent.append(request.get('message') or ''), {'status': 'admitted'})[1])
        self.assertIn(preparation_state.LOST_HOLD, sent[-1])
        with self.store.connect() as db:
            newest = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()[0]
            self.assertTrue(preparation_state.lost_hold(db, sid, newest))
            preparation_state.note_saved(db, newest, preparation_state.datetime.datetime.now(dt.timezone.utc).isoformat())
            self.assertFalse(preparation_state.lost_hold(db, sid, 'a-later-run'))  # saved since: nothing to say

    def test_a_slack_read_in_between_never_gives_a_second_hand_back(self):
        """Handed back for newer messages, then carried on after a Slack read, then held again: it lands. Each wait made the
        to-do forget the other, and one whose people kept writing went round for over an hour."""
        app, sid, job, yes = self.judged_meanwhile('open')
        self.ended(job)
        app.preparation_step(lambda request: {'status': 'admitted'})
        with self.store.connect() as db:
            second = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()[0]
        self.ended(second)
        self.assertTrue(self.store.resume_slack_run(sid, second))
        app.preparation_step(lambda request: {'status': 'admitted'})
        with self.store.connect() as db:
            third = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()[0]
        self.assertNotIn(third, (job, second))
        self.read_at = time.time() - 6 * 3600
        self.commit([])
        self.assertEqual(self.save(app, sid, third)['status'], 'held')
        self.commit([message(TRIO, 'U0SAM00001', '2026-11-09T10:10:00+00:00', 'Wait, which day again?')], trio_scan=time.time())
        app.handled_check_model = lambda config, text: json.dumps([{'todo': sid, 'state': 'open', 'event_id': yes, 'reason': 'not yet'}])
        self.assertEqual(app.held_run(), ['saved'])
        self.assertEqual(self.row(sid, third)['status'], 'prepared')

    def test_a_save_too_long_is_refused_while_the_run_is_there(self):
        app = self.team_app()
        sid, job = self.running(app)
        with self.assertRaisesRegex(ValueError, 'at most 1000 characters'):
            self.save(app, sid, job, body='x' * 1001)
        self.assertIsNone(self.row(sid, job)['held'])

    def held(self, key=''):
        app = self.team_app()
        sid, job = self.running(app, key)
        self.assertEqual(self.save(app, sid, job)['status'], 'held')
        return app, sid, job

    def test_a_stop_drops_the_held_save(self):
        app, sid, job = self.held()
        self.store.stop_chat(sid, job, 'Stop')
        self.slack_reads()
        self.assertEqual(app.held_run(), ['replaced'])
        self.assertEqual((self.row(sid, job)['status'], self.row(sid, job)['prep']), ('accepted', 'blocked'))

    def test_a_refused_release_ends_the_run_with_its_retry(self):
        app, sid, job = self.held()
        app.preparation_step(lambda request: {'status': 'ok'})
        self.commit([], trio_scan=time.time())
        with patch.object(self.store, 'prepare', side_effect=ValueError('refused')):
            self.assertEqual(app.held_run(), ['refused'])
        app.preparation_step(lambda request: {'status': 'ok'})  # the run's end counts now
        state = self.row(sid, job)
        self.assertEqual((state['prep'], state['prep_error'], state['held'], state['held_end']),
                         ('queued', 'run_ended_without_preparation', None, 'refused'))
        self.assertNotEqual(state['prep_job'], job)

    def test_a_refused_already_done_save_ends_as_refused(self):
        app, sid, job = self.held()
        yes = self.slack_reads()
        app.handled_check_model = lambda config, text: json.dumps([{'todo': sid, 'state': 'done', 'event_id': yes, 'reason': 'Sam said yes'}])
        with patch.object(self.store, 'prepare', side_effect=ValueError('refused')):
            self.assertEqual(app.held_run(), ['refused'])
        self.assertEqual((self.row(sid, job)['status'], self.row(sid, job)['held']), ('accepted', None))

    def test_a_release_that_keeps_failing_ends_and_never_holds_up_the_others(self):
        app, first, job = self.held()
        _, second, other = self.held('-2')
        self.commit([], trio_scan=time.time())
        prepare = self.store.prepare

        def broken(sid, *rest, **more):
            if sid == first:
                raise sqlite3.OperationalError('disk I/O error')  # not a ValueError
            return prepare(sid, *rest, **more)
        with patch.object(self.store, 'prepare', side_effect=broken):
            self.assertEqual(app.held_run(), ['failed', 'saved'])
            self.assertEqual(self.row(second, other)['status'], 'prepared')
            for _ in range(handled_check.HELD_TRIES - 2):
                self.assertEqual(app.held_run(), ['failed'])
            self.assertEqual(app.held_run(), ['refused'])
        self.assertEqual((self.row(first, job)['held'], self.row(first, job)['held_end']), (None, 'refused'))
        self.assertEqual(app.held_run(), [])

    def test_a_save_held_far_too_long_ends_as_refused(self):
        app, sid, job = self.held()
        early = (dt.datetime.fromisoformat(MONDAY) - dt.timedelta(seconds=handled_check.HOLD_SECONDS + handled_check.HELD_GRACE + 1)).isoformat()
        with self.store.connect() as db:
            db.execute('UPDATE preparation_runs SET held_at=? WHERE job_id=?', (early, job))
        self.assertEqual(app.held_run(), ['refused'])  # its run's retry takes over

    def test_a_gateway_outage_past_the_deadline_never_drops_a_held_save(self):
        app, sid, job = self.held()
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET started_at=? WHERE job_id=?', ((dt.datetime.fromisoformat(MONDAY) - dt.timedelta(hours=1)).isoformat(), job))
        app.preparation_step(lambda request: {'status': 'unavailable'})
        self.assertEqual(self.row(sid, job)['prep'], 'running')  # not blocked as overdue: its save is still to land
        self.commit([], trio_scan=time.time())
        self.assertEqual(app.held_run(), ['saved'])
        self.assertEqual(self.row(sid, job)['status'], 'prepared')

    def test_the_held_save_is_sealed_at_rest(self):
        self.held()
        raw = sqlite3.connect(Path(self.tmp.name) / 'events.sqlite')
        self.addCleanup(raw.close)
        kept = raw.execute('SELECT held FROM preparation_runs WHERE held IS NOT NULL').fetchone()[0]
        self.assertNotIn('Handoff to Sam', repr(kept))
        self.assertNotIn('Can you cover chat', repr(kept))

    def test_what_a_handed_back_run_reads_is_sealed_at_rest(self):
        _, _, job, yes = self.judged_meanwhile('open')
        raw = sqlite3.connect(Path(self.tmp.name) / 'events.sqlite')
        self.addCleanup(raw.close)
        note = raw.execute('SELECT held_note FROM preparation_runs WHERE job_id=?', (job,)).fetchone()[0]
        self.assertTrue(note)
        for private in (f'event {yes}', 'mpdm-riley', 'Sam'):
            self.assertNotIn(private, repr(note))

    def test_a_run_can_t_mark_its_own_save_held(self):
        app, sid, job = self.held()
        self.slack_reads()
        with self.assertRaisesRegex(ValueError, 'read what came after'):  # the run reads them; no background judgment
            self.save(app, sid, job, _held=True)

    def held_since(self, job, seconds):
        with self.store.connect() as db:
            db.execute('UPDATE preparation_runs SET held_at=? WHERE job_id=?',
                       ((dt.datetime.fromisoformat(MONDAY) - dt.timedelta(seconds=seconds)).isoformat(), job))

    def unjudged_holds_then_lands(self, app, sid, job):
        """No judgment now is no reason for a whole new run: it stays held while its hold lasts, then lands as it is."""
        self.assertEqual(app.held_run(), ['held'])
        self.assertEqual((self.row(sid, job)['status'], self.row(sid, job)['prep_job']), ('accepted', job))
        self.held_since(job, handled_check.HOLD_SECONDS + 1)
        self.assertEqual(app.held_run(), ['saved'])
        self.assertEqual((self.row(sid, job)['status'], self.row(sid, job)['prep_job']), ('prepared', job))

    def test_no_background_turn_while_the_check_rests(self):
        app, sid, job = self.held()
        self.slack_reads()
        model_reply.waiting(app, 'handled-check').missed(['another'])  # a reply a moment ago couldn't be read
        self.unjudged_holds_then_lands(app, sid, job)

    def test_no_background_turn_while_background_work_pauses(self):
        app, sid, job = self.held()
        self.slack_reads()
        del app.handled_check_model
        app.background_pause = lambda **more: True
        with patch.object(handled_check, 'openclaw_model', return_value='model'), \
                patch('model_service.run', side_effect=AssertionError('no turn while paused')):
            self.unjudged_holds_then_lands(app, sid, job)

    def one_turn_at_most(self, reply):
        """A turn that leaves this to-do out, can't be read or fails: the save lands as it is after that one turn, never
        a turn every 10-second pass for its whole hold. What came is the shown to-do's own check (handled_step)."""
        app, sid, job = self.held()
        self.slack_reads()
        turns = []

        def model(config, text):
            turns.append(text)
            if reply is None:
                raise OSError('model timed out')
            return reply
        app.handled_check_model = model
        app.held_run()
        once = len(turns)  # one judgment: an unreadable reply is asked once more within it (model_reply.ask)
        self.assertEqual(once, 2 if reply == 'not json' else 1)
        for _ in range(4):
            app.held_run()
        self.assertEqual(len(turns), once)
        self.assertEqual((self.row(sid, job)['status'], self.row(sid, job)['held_end']), ('prepared', 'saved'))

    def test_a_held_save_costs_one_turn_when_the_answer_leaves_it_out(self):
        self.one_turn_at_most('[]')

    def test_a_held_save_costs_one_turn_when_the_answer_is_unreadable(self):
        self.one_turn_at_most('not json')

    def test_a_held_save_costs_one_turn_when_the_model_fails(self):
        self.one_turn_at_most(None)

    def test_a_release_never_saves_a_hold_the_run_replaced_meanwhile(self):
        """The release read save 1; the run held save 2 before the release saved: save 1 never lands, save 2 does."""
        app, sid, job = self.held()
        self.commit([], trio_scan=time.time())
        with self.store.connect() as db:
            read = dict(db.execute('SELECT job_id,suggestion_id,held,held_at,held_seq FROM preparation_runs WHERE job_id=?', (job,)).fetchone())
        prepare = self.store.prepare

        def meanwhile(*args, **more):
            with self.store.connect() as db:  # the live run's newer save, held between the read and the save
                db.execute('UPDATE preparation_runs SET held=?,held_seq=held_seq+1 WHERE job_id=?',
                           (json.dumps({'args': {**json.loads(read['held'])['args'], 'body': 'Handoff to Sam, newer.'},
                                        'actions': json.loads(read['held'])['actions']}), job))
            return prepare(*args, **more)
        with patch.object(self.store, 'prepare', side_effect=meanwhile):
            self.assertEqual(app.held_release(read), 'held')
        self.assertEqual(self.row(sid, job)['status'], 'accepted')  # the older save didn't land
        self.assertEqual(app.held_run(), ['saved'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT body FROM suggestions WHERE id=?', (sid,)).fetchone()[0], 'Handoff to Sam, newer.')

    def workspace(self):
        space = Path(self.tmp.name) / 'workspace'
        (space / 'memory/assistant').mkdir(parents=True)
        (space / 'memory/assistant/x.md').write_text('Coverage plan\n', encoding='utf-8')
        clip = patch_everywhere(machine_config, 'WORKSPACE', space)
        clip.start()
        self.addCleanup(clip.stop)

    def kept_files(self, sid):
        with self.store.connect() as db:
            return [(v['how'], v['job_id'], v['path']) for v in result_files.versions(db, sid)]

    def test_a_save_that_links_a_file_nobody_wrote_is_refused(self):
        self.workspace()
        app = self.team_app()
        sid, job = self.running(app)
        with self.assertRaisesRegex(ValueError, 'memory/assistant/gone.md does not exist: write it first'):
            self.save(app, sid, job, body='Your schedule is ready. [Schedule](memory/assistant/gone.md)')
        self.assertEqual(self.save(app, sid, job, body='Your schedule is ready. [Schedule](memory/assistant/x.md)')['status'], 'held')

    def test_the_files_a_held_save_links_are_kept_once_it_lands(self):
        self.workspace()
        app = self.team_app()
        sid, job = self.running(app)
        self.assertEqual(self.save(app, sid, job, body='Handoff ready. [Plan](memory/assistant/x.md)')['status'], 'held')
        for _ in range(2):
            app.preparation_step(lambda request: {'status': 'ok'})  # the run ended, checked again: nothing kept while held
        self.assertEqual(self.kept_files(sid), [])
        self.commit([], trio_scan=time.time())
        self.assertEqual(app.held_run(), ['saved'])
        self.assertEqual(self.kept_files(sid), [('saved', job, 'memory/assistant/x.md')])

    def test_a_held_save_closed_as_done_keeps_the_files_its_draft_linked(self):
        self.workspace()
        app = self.team_app()
        sid, job = self.running(app)
        self.assertEqual(self.save(app, sid, job, body='Handoff ready. [Plan](memory/assistant/x.md)')['status'], 'held')
        yes = self.slack_reads()
        app.handled_check_model = lambda config, text: json.dumps([{'todo': sid, 'state': 'done', 'event_id': yes, 'reason': 'Sam said yes'}])
        self.assertEqual(app.held_run(), ['closed'])
        self.assertEqual(self.kept_files(sid), [('saved', job, 'memory/assistant/x.md')])

    def test_ending_a_hold_never_ends_a_newer_save_of_the_run(self):
        app, sid, job = self.held()
        with self.store.connect() as db:
            read = dict(db.execute('SELECT job_id,held_seq FROM preparation_runs WHERE job_id=?', (job,)).fetchone())
        self.assertEqual(self.save(app, sid, job, body='Handoff to Sam, newer.')['status'], 'held')
        self.assertEqual(app.held_end(read, 'saved'), 'held')
        self.assertIn('newer', json.loads(self.row(sid, job)['held'])['args']['body'])

    def test_a_note_or_a_to_do_without_people_is_never_held(self):
        sid, app = self.card(), self.app()
        self.assertIsNone(app.handled_gate(sid, 'job2', [{'kind': 'open', 'url': 'https://example.com'}]))
        self.assertIsNone(app.handled_gate(sid, None, self.HANDOFF))  # no run: nothing to wait on

    # a to-do already shown

    def test_a_shown_to_do_closes_when_a_newer_message_shows_it_done_and_is_judged_once(self):
        sid, app = self.card(), self.app()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(self.HANDOFF[0]), sid))
        calls = []
        app.handled_check_model = lambda config, text: (calls.append(text), '[]')[1]
        self.assertEqual(app.handled_step(), 0)
        self.assertEqual(calls, [])  # nothing newer: no model turn
        yes = self.slack_reads()
        self.assertEqual(app.handled_step(), 0)  # read, judged open
        self.assertEqual(len(calls), 1)
        self.assertIn('Yes, of course I can.', calls[0])
        app.handled_step()
        self.assertEqual(len(calls), 1)  # the same messages are judged once
        self.commit([message(TRIO, 'U0SAM00001', '2026-11-09T10:20:00+00:00', 'I will take chat tomorrow, no worries.')], trio_scan=time.time())
        later = self.event('U0SAM00001', TRIO, latest=True)
        app.handled_check_model = lambda config, text: json.dumps([{'todo': sid, 'state': 'done', 'event_id': later, 'reason': 'Sam took chat for tomorrow'}])
        self.assertEqual(app.handled_step(), 1)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0], 'completed')
            last = todo_moves.history(db, sid)[-1]
            self.assertEqual((last['to'], last['reason']), ('completed', 'by_itself_handled'))
        self.assertNotEqual(yes, later)
        self.assertFalse(self.store.close_handled(sid, 'again', [later]))  # once

    def test_a_to_do_without_a_message_to_send_closes_when_the_owner_settled_it_in_its_conversation(self):
        """An answer the owner owes, with nothing drafted: they answered in the DM itself. The same short turn reads it."""
        sid = self.store.suggest('work:ana-off', 'Answer Ana about tomorrow', 'Ana is off tomorrow.', [self.event('U0ANA00001', DM)])['id']
        app, calls = self.app(), []
        app.handled_check_model = lambda config, text: (calls.append(text), '[]')[1]
        self.assertEqual(app.handled_step(), 0)  # judged open: it stays
        self.assertIn('what the to-do says (no message drafted)', calls[0])
        self.assertIn('Of course. Let me inform Sam too', calls[0])
        self.assertIn('from the owner', calls[0])
        app.handled_step()
        self.assertEqual(len(calls), 1)  # judged once
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0], 'pending')
        app._handled_judged = {}
        app.handled_check_model = lambda config, text: json.dumps([{'todo': sid, 'state': 'done', 'event_id': self.ask, 'reason': 'Answered Ana in Slack'}])
        self.assertEqual(app.handled_step(), 1)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0], 'completed')

    def test_a_reply_that_cannot_be_read_judges_nothing_and_is_asked_a_few_times_only(self):
        sid = self.store.suggest('work:ana-off', 'Answer Ana about tomorrow', 'Ana is off tomorrow.', [self.event('U0ANA00001', DM)])['id']
        good = json.dumps([{'todo': sid, 'state': 'done', 'event_id': self.ask, 'reason': 'Answered Ana in Slack'}])
        app, calls, replies = self.app(), [], iter(['Looks done to me.', good[:-8], good[:-8], good])
        app.handled_check_model = lambda config, text: (calls.append(text), next(replies))[1]
        self.assertEqual(app.handled_step(), 0)
        self.assertEqual((len(calls), app.__dict__.get('_handled_judged')), (2, {}))
        self.assertEqual(app.handled_step(), 0)  # it rests first
        self.assertEqual(len(calls), 2)
        with patch.object(model_reply, 'REST_SECONDS', 0):
            broken, asked = self.app(), []
            broken.handled_check_model = lambda config, text: (asked.append(text), '[{"todo"')[1]
            for _ in range(10):
                broken.handled_step()
            self.assertEqual(len(asked), 2 * model_reply.TRIES)
            self.assertEqual(app.handled_step(), 1)  # read on the second ask
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()[0], 'completed')

    def test_a_to_do_that_looks_done_or_waits_on_others_is_not_read_again(self):
        sid = self.store.suggest('work:ana-off', 'Answer Ana about tomorrow', 'Ana is off tomorrow.', [self.event('U0ANA00001', DM)])['id']
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'waiting', 'waiting_on': 'Ana'}), sid))
        app, calls = self.app(), []
        app.handled_check_model = lambda config, text: (calls.append(text), '[]')[1]
        app.handled_step()
        self.assertEqual(calls, [])


class HeldCrossChannel(unittest.TestCase):
    def test_sent_mail_can_close_a_chat_to_do_before_the_first_notification(self):
        with tempfile.TemporaryDirectory() as tmp, pinned('2026-11-13T11:00:00+00:00') as clock:
            chat = {'id': 'chat', 'service': 'linkedin', 'boundary': 'work:Example'}
            mail = {'id': 'mail', 'service': 'gmail', 'boundary': 'work:Example', 'email': 'owner@example.test'}
            app = object.__new__(machine_main.App)
            store = app.store = machine_main.Store(Path(tmp) / 'events.sqlite', protect=True)
            app.config = {'accounts': [chat, mail]}
            store.accounts = app.config['accounts']

            def add(account, kind, key, body, **meta):
                store.commit_page(account, {}, [{'account_id': account, 'kind': kind, 'source_id': key,
                                                 'occurred_at': timeutil.now(), 'body': body, 'title': 'Workshop',
                                                 'metadata': meta, 'deleted': False}])
                with store.connect() as db:
                    return db.execute('SELECT id FROM events WHERE source_id=?', (key,)).fetchone()[0]

            person = {'conversation_id': 'workshop', 'chat_name': 'Workshop guest'}
            address = 'guest@example.test'
            def send(key, words, to=address):
                return add('mail', 'gmail.message', key, words, **{'labels': ['SENT'], 'from': mail['email'],
                                                                   'to': to, 'thread_id': key})

            old = send('old', 'Those were the directions for last year.')
            clock.move(minutes=1)
            first = add('chat', 'linkedin.message', 'chat-1', 'I cannot find the details for this year.', **person)
            second = add('chat', 'linkedin.message', 'chat-2', 'Could you email the directions again?', **person)
            alert = add('phone', 'android.notification', 'alert', 'New chat message')
            clock.move(minutes=1)
            held = '2026-11-16T08:05:00+00:00'
            evidence = [first, second, alert]
            sid = store.suggest('workshop:directions', 'Email the workshop directions', 'The guest needs another copy.',
                                evidence, when=held)['id']
            clock.move(minutes=6)
            unrelated = send('unrelated', 'Take the side entrance by the red gate.', 'someone-else@example.test')
            promise = send('promise', 'I will send them when I get back.')
            with store.connect() as db:
                graph.build(db, app.config, timeutil.now())
                self.assertEqual(app.handled_since(db, evidence, app.handled_people(db, evidence)), [])
                graph.merge(db, 'li:workshop', 'email:' + address, True, timeutil.now(), source='owner')
            seen = []
            app.handled_check_model = lambda config, prompt: (seen.append(prompt), json.dumps([{'todo': sid, 'state': 'open'}]))[1]
            self.assertEqual(app.handled_step(), 0)
            self.assertEqual(len(seen), 1)
            self.assertIn('I will send them when I get back.', seen[0])
            self.assertIn('from the owner, on another channel', seen[0])
            for eid in (old, unrelated):
                self.assertNotIn(f'- event {eid}:', seen[0])

            clock.move(minutes=2)
            sent = send('sent', 'Enter from Pine Street and take the stairs to room four.')
            send('other-matter', 'The invoice for the coffee is due next week.')
            with store.connect() as db:
                graph.build(db, app.config, timeutil.now())
            def judge(config, prompt):
                self.assertNotIn(f'- event {promise}:', prompt)  # read before and left open
                self.assertIn(f'- event {sent}: gmail', prompt)
                self.assertIn('Enter from Pine Street', prompt)
                return json.dumps([{'todo': sid, 'state': 'done', 'event_id': sent, 'reason': 'Sent the directions by email'}])
            app.handled_check_model = judge
            self.assertEqual(app.handled_step(), 1)
            with store.connect() as db:
                row = db.execute('SELECT status,deliver_after,handled_hint,undo_until FROM suggestions WHERE id=?', (sid,)).fetchone()
                self.assertEqual((row['status'], row['deliver_after']), ('completed', held))
                self.assertGreater(row['undo_until'], timeutil.now())
                self.assertEqual(json.loads(row['handled_hint'])['event_ids'], [sent])
                self.assertEqual(db.execute('SELECT status FROM deliveries WHERE suggestion_id=?', (sid,)).fetchone()[0], 'cancelled')
            clock.move(minutes=1)
            self.assertTrue(store.decide(sid, 'undo', '', 'fixture-undo', 'dashboard')['undone'])
            self.assertIn('skipped', store.looks_handled(sid, 'Sent the directions by email', [sent]))
            self.assertEqual(app.handled_step(), 0)
            with store.connect() as db:
                self.assertEqual(tuple(db.execute(
                    'SELECT s.status,s.deliver_after,d.status FROM suggestions s JOIN deliveries d ON d.suggestion_id=s.id WHERE s.id=?',
                    (sid,)).fetchone()), ('pending', held, 'queued'))


if __name__ == '__main__':
    unittest.main()
