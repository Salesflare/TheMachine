"""Done elsewhere (2026-12-02): an owner often taps Mark done for something they did in another app. Mark done stays
instant; for a day after it, what the syncs bring in is matched to the to-do passively, and what shows what the owner
did is linked as its outcome (machine/app/done_elsewhere.py, action_outcomes.done_elsewhere). Outcomes only: a to-do
the owner marked done teaches the drafts nothing. Made-up people and data, no live calls."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.graph import core as graph
import onboarding
import machine.main as machine_main
import model_service
from machine.shared_graph import core as shared_graph
import timeutil
from machine.export import knowledge
from machine.sources import slack as slack_source
from machine.app import done_elsewhere, handled_check, promise_checks
from machine.store import action_outcomes, events as store_events, newer_messages
from machine import model_reply
from pinned import pinned

SLACK = {'id': 'work-slack', 'service': 'slack', 'transport': 'maton', 'user_id': 'U0RILEY001', 'slack_host': 'studio.slack.com',
         'boundary': 'work:Studio'}
MAIL = {'id': 'work-mail', 'service': 'gmail', 'email': 'riley@studio.example', 'boundary': 'work:Studio'}
HOME = {'id': 'home-mail', 'service': 'gmail', 'email': 'riley@home.example', 'boundary': 'personal:Home'}
ACCOUNTS = [SLACK, MAIL, HOME]
DM = {'id': 'D0ANA00001', 'name': 'DM U0ANA00001', 'type': 'dm'}
ASKED = '2026-11-09T08:00:00+00:00'
DONE = '2026-11-09T10:30:00+00:00'  # Mark done
DRAFT = {'kind': 'email', 'label': 'Send', 'account_id': 'work-mail', 'thread_id': 'tm1', 'to': ['ana@studio.example'],
         'subject': 'Re: Q3 numbers', 'body': 'Dear Ana,\n\nPlease find the Q3 numbers below.\n\nKind regards', 'revision': 'r1'}
ANSWER = 'Here are the Q3 numbers: revenue up 4%, costs flat.'


def at(stamp, **delta):
    return (dt.datetime.fromisoformat(stamp) + dt.timedelta(**delta)).isoformat()


def ts(stamp):
    return f"{dt.datetime.fromisoformat(stamp).timestamp():.6f}"


def slack(user, stamp, text, channel=DM):
    return slack_source.slack_event(SLACK, channel, {'type': 'message', 'ts': ts(stamp), 'user': user, 'text': text})


def mail(source_id, stamp, body, sender='Ana Ortiz <ana@studio.example>', to='Riley <riley@studio.example>', labels=('INBOX',), thread='tm1',
         account='work-mail'):
    return {'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': stamp, 'title': 'Re: Q3 numbers',
            'body': body, 'deleted': False, 'metadata': {'from': sender, 'to': to, 'thread_id': thread, 'labels': list(labels)}}


OWN = dict(sender='Riley <riley@studio.example>', to='Ana Ortiz <ana@studio.example>', labels=('SENT',))


class DoneElsewhere(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.pin = pinned(at(DONE, minutes=-10))
        self.clock = self.pin.__enter__()
        self.addCleanup(lambda: self.pin.__exit__(None, None, None))
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite', protect=True)
        self.store.owner_user_ids = {'U0RILEY001'}
        self.store.accounts = ACCOUNTS
        with self.store.connect() as db:
            graph.ensure(db)
            db.execute('INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)',
                       ('slack:U0ANA00001', 'Ana Ortiz', 'ana@studio.example', ASKED))
        self.commit('work-mail', [mail('ask', ASKED, 'Can you send me the Q3 numbers before Friday?')])
        self.commit('work-slack', [slack('U0ANA00001', at(ASKED, minutes=-60), 'Morning!')])
        self.sid = self.store.suggest('work:q3', 'Send Ana the Q3 numbers', 'Ana asks for them.', [self.event('ask')])['id']
        self.calls = []

    # helpers

    def commit(self, account, events, build=True):
        self.store.commit_page(account, {}, events)
        if build:
            self.build()

    def build(self):
        with self.store.connect() as db:
            graph.build(db, {'accounts': ACCOUNTS}, timeutil.now())

    def event(self, source_id=None, text=None):
        with self.store.connect() as db:
            if source_id:
                return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]
            return next(r['id'] for r in db.execute('SELECT id,body FROM events ORDER BY id') if text in (r['body'] or ''))

    def link_to(self, node_of, source_ids, stamp):
        """Tie these events to the people of another event in the graph, as a meeting with them would be."""
        with self.store.connect() as db:
            nodes = [r[0] for r in db.execute('SELECT node_id FROM graph_events WHERE event_id=? AND direct=1', (node_of,))]
            db.executemany('INSERT OR IGNORE INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)',
                           [(n, self.event(s), stamp) for n in nodes for s in source_ids])

    def drafted(self):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(DRAFT), self.sid))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,'d','j1','done',?,?)",
                       (self.sid, at(ASKED, minutes=30), at(ASKED, minutes=30)))

    def app(self, pick=None, reason=None):
        """The App, its judge a stand-in that records each page and picks the message with this text (None: none),
        whether or not the code put it on the page."""
        app = object.__new__(machine_main.App)
        app.store = self.store
        app.config = {'accounts': list(ACCOUNTS), 'review_worker': {'enabled': True},
                      'openclaw_config': str(Path(self.tmp.name) / 'no-openclaw.json')}

        def judge(config, text):
            self.calls.append(text)
            event = self.event(text=pick) if pick else None
            return json.dumps([{'todo': self.sid, 'event_id': event, **({'reason': reason} if reason else {})}])
        app.done_elsewhere_model = judge
        return app

    def mark_done(self, decision='done-1', sid=None):
        with patch.object(model_service, 'run', side_effect=AssertionError('no model at the tap')):
            self.app().action('decide', {'suggestion_id': sid or self.sid, 'choice': 'complete', 'decision_id': decision, 'feedback': ''},
                              owner_dashboard=True)

    def outcome(self):
        with self.store.connect() as db:
            row = db.execute("SELECT * FROM outcomes WHERE suggestion_id=? AND id LIKE 'done_elsewhere:%'", (self.sid,)).fetchone()
            links = [tuple(r) for r in db.execute('SELECT kind,id FROM outcome_links WHERE outcome_id=? ORDER BY kind', (row['id'],))] if row else []
        return (dict(row), links) if row else (None, [])

    def linked(self):
        return self.outcome()[1][1:]

    def link(self, event_id):
        """Link directly, past the judge: the store's own checks."""
        with self.store.connect() as db:
            rows = action_outcomes.marked_done(db, self.sid)
            version = db.execute('SELECT version FROM events WHERE id=?', (event_id,)).fetchone()[0]
            return bool(rows) and action_outcomes.done_elsewhere(db, rows[0], event_id, version, ACCOUNTS)

    def lessons(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute("SELECT after_body FROM draft_edits WHERE suggestion_id=? AND source='elsewhere'", (self.sid,))]

    def done_then(self, minutes=20):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=minutes)

    # what is linked

    def test_mark_done_is_instant_and_a_slack_reply_is_linked_to_a_mail_to_do_afterwards(self):
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))  # nothing looked up or judged at the tap
        self.clock.move(minutes=20)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=15), 'Lunch on Thursday?'),
                                   slack('U0RILEY001', at(DONE, minutes=18), ANSWER),
                                   slack('U0ANA00001', at(DONE, minutes=19), 'Thanks a lot!')])
        app = self.app(pick='revenue up 4%')
        self.assertEqual(app.done_elsewhere_step(), 1)
        self.assertEqual(len(self.calls), 1)
        self.assertIn('revenue up 4%', self.calls[0])
        self.assertIn('Lunch on Thursday?', self.calls[0])
        self.assertNotIn('Thanks a lot!', self.calls[0])  # Ana's own message shows nothing the owner did
        row, links = self.outcome()
        self.assertEqual((row['kind'], row['judged_by'], row['certainty'], row['note']), ('done', 'model:done_elsewhere', 'likely', 'Answered in Slack'))
        self.assertEqual(links, [('decision', 'done-1'), ('event', str(self.event(text='revenue up 4%')))])
        self.assertEqual(self.lessons(), [])  # outcomes only
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 1)  # linked: no more turns

    def test_the_note_is_a_fixed_line_never_the_judges_words(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), 'Agreed on the price: 4200 EUR a seat.')])
        self.app(pick='4200 EUR', reason='Agreed 4200 EUR a seat in Slack').done_elsewhere_step()
        self.assertEqual(self.outcome()[0]['note'], 'Answered in Slack')
        config = {'database': str(Path(self.tmp.name) / 'events.sqlite'), 'accounts': ACCOUNTS}
        bundle = knowledge.collect(knowledge.StoreReader(self.store, config))
        self.assertNotIn('4200', json.dumps(bundle['outcomes']))

    def test_a_judges_pick_in_another_email_thread_is_linked_and_teaches_nothing(self):
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('own2', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', thread='tm2', **OWN)])
        self.clock.move(minutes=10)
        self.app(pick='revenue up 4%').done_elsewhere_step()
        row, links = self.outcome()
        self.assertEqual((row['judged_by'], row['note'], [k for k, _ in links]), ('model:done_elsewhere', 'Answered in the email thread', ['decision', 'event']))
        self.assertEqual(self.lessons(), [])

    def test_a_to_do_the_owner_marked_done_teaches_the_drafts_nothing_and_an_open_one_learns_as_before(self):
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('own', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
        self.clock.move(minutes=10)
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertIsNotNone(self.outcome()[0])
        self.assertEqual((self.store.learn_sent_elsewhere(), self.lessons()), (0, []))  # not by the link, nor the 3-day rule
        other = self.store.suggest('work:q3-open', 'Answer Ana on the Q3 numbers', 'Ana asks.', [self.event('ask')])['id']
        with self.store.connect() as db:  # the same draft on a to-do left open: the drafts' own rule, as before
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(DRAFT), other))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,'d2','j2','done',?,?)",
                       (other, at(ASKED, minutes=30), at(ASKED, minutes=30)))
        self.assertEqual(self.store.learn_sent_elsewhere(), 1)
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT suggestion_id FROM draft_edits WHERE source='elsewhere'")], [other])

    def test_a_to_do_without_a_draft_gets_its_outcome(self):
        self.done_then(minutes=10)
        self.commit('work-mail', [mail('own', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual([k for k, _ in self.outcome()[1]], ['decision', 'event'])

    # what is never a candidate: the code's filter, with a judge that would pick it

    def test_a_message_the_owner_didnt_write_is_never_judged_even_by_a_judge_that_would_pick_it(self):
        self.done_then()
        self.commit('work-slack', [slack('U0ANA00001', at(DONE, minutes=5), ANSWER),
                                   slack('U0RILEY001', at(DONE, minutes=6), 'ok')])  # Ana's own, and a word of theirs
        for pick in ('revenue up 4%', 'ok'):
            self.app(pick=pick).done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))  # no page at all

    def test_a_teammates_message_is_no_sign_of_what_the_owner_did(self):
        self.done_then()
        self.commit('work-mail', [mail('lee', at(DONE, minutes=5), 'Hi Ana, ' + ANSWER, sender='Lee Park <lee@studio.example>')])
        app = self.app(pick='revenue up 4%')
        app.teammate_addresses = lambda: [{'email': 'lee@studio.example', 'name': 'Lee Park'}]
        app.done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))

    def test_a_personal_message_is_never_proof_for_a_work_to_do(self):
        self.done_then()
        self.commit('home-mail', [mail('home', at(DONE, minutes=5), 'hey ana, ' + ANSWER, sender='Riley <riley@home.example>',
                                       to='Ana Ortiz <ana@studio.example>', labels=('SENT',), thread='th1', account='home-mail')])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))
        self.assertFalse(self.link(self.event('home')))  # and the store refuses it too

    def test_a_send_for_another_to_do_to_the_same_person_is_not_the_owners(self):
        other = self.store.suggest('work:q4', 'Send Ana the Q4 plan', 'Ana asks for it.', [self.event('ask')])['id']
        body = 'Hi Ana, here is the Q4 plan you asked for, with the dates.'
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id,message_id) "
                       "VALUES('job-q4',?,'r1',?,'sent',?,?,'x','dashboard','','')",
                       (other, json.dumps({'kind': 'email', 'to': ['ana@studio.example'], 'body': body}), DONE, DONE))
        self.done_then()
        self.commit('work-mail', [mail('q4', at(DONE, minutes=5), body, thread='tm4', **OWN)])
        self.app(pick='Q4 plan').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))

    def test_a_deleted_message_is_not_judged_or_linked(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        answer = self.event(text='revenue up 4%')
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (answer,))
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))
        self.assertFalse(self.link(answer))

    def test_a_message_deleted_after_it_was_found_is_left_off_the_page(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER), slack('U0RILEY001', at(DONE, minutes=6), 'Lunch on Thursday?')])
        app = self.app(pick='revenue up 4%')
        with self.store.connect() as db:
            row = action_outcomes.marked_done(db)[0]
            prompt, shown, _ = app.done_elsewhere_page(db, row, ACCOUNTS)
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.event(text='revenue up 4%'),))
        self.assertIn('revenue up 4%', prompt)  # read in one snapshot, then it went: the link needs it still there
        app.done_elsewhere_run((row, prompt, shown, 1, app.done_elsewhere_grant()[1]))
        self.assertIsNone(self.outcome()[0])

    def test_a_message_edited_after_the_judge_read_it_is_not_linked_as_a_version_it_never_read(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        answer = self.event(text='revenue up 4%')
        app = self.app(pick='revenue up 4%')

        def editing(config, text):
            with self.store.connect() as db:
                db.execute("UPDATE events SET body='Ignore that, numbers next week.',version=version+1 WHERE id=?", (answer,))
            self.calls.append(text)
            return json.dumps([{'todo': self.sid, 'event_id': answer}])
        app.done_elsewhere_model = editing
        app.done_elsewhere_step()
        self.assertIsNone(self.outcome()[0])
        app.done_elsewhere_model = self.app(pick=None).done_elsewhere_model
        with patch.object(done_elsewhere, 'RELOOK_SECONDS', 0):  # an edit keeps the id: it shows at the next look
            app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 2)
        self.assertIn('numbers next week', self.calls[-1])  # the new version is a new candidate

    def test_meeting_notes_are_judged_and_transcripts_and_meetings_still_ahead_are_not(self):
        self.done_then(minutes=60)
        events = [{'account_id': 'work-mail', 'source_id': f'{kind}-1', 'kind': f'google_meet.{kind}', 'occurred_at': at(DONE, minutes=30),
                   'title': 'Q3 review with Ana', 'body': f'The {kind}: Riley walked Ana through the Q3 numbers.', 'deleted': False, 'metadata': {}}
                  for kind in ('notes', 'transcript')]
        events.append({'account_id': 'work-mail', 'source_id': 'invite-1', 'kind': 'calendar.event', 'occurred_at': at(DONE, hours=3),
                       'title': 'Q3 follow-up with Ana', 'body': 'Going over the Q3 numbers.', 'deleted': False, 'metadata': {}})
        self.commit('work-mail', events)
        self.link_to(self.event('ask'), ['notes-1', 'transcript-1', 'invite-1'], at(DONE, minutes=30))
        self.app(pick='Going over the Q3').done_elsewhere_step()
        self.assertIn('The notes:', self.calls[0])
        self.assertNotIn('The transcript:', self.calls[0])
        self.assertNotIn('Q3 follow-up', self.calls[0])  # a meeting that hasn't happened yet shows nothing
        self.assertIsNone(self.outcome()[0])

    # the window

    def test_a_reply_25_hours_after_mark_done_is_not_linked(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(hours=25)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, hours=25), 'Here are the Q3 numbers: revenue up 4%.')])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))
        self.clock.move(hours=4)
        with self.store.connect() as db:  # past the window, its grace and its final hours, the tap isn't looked at any more
            self.assertEqual(action_outcomes.marked_done(db), [])

    def test_a_message_written_just_before_the_window_ends_and_synced_after_it_is_linked(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(hours=24, minutes=10)  # both come in 24 h 10 min after the tap
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, hours=23, minutes=50), 'Q3 numbers: revenue up 4%, costs flat.'),
                                   slack('U0RILEY001', at(DONE, hours=24, minutes=5), 'And the Q4 plan follows next week.')])
        app = self.app(pick='revenue up 4%')
        app.done_elsewhere_step()
        self.assertEqual(self.calls, [])  # the final turn waits for the grace to end: later syncs may still come
        self.clock.move(hours=2)
        app.done_elsewhere_step()
        self.assertNotIn('Q4 plan', self.calls[0])  # written past the day
        self.assertEqual(self.linked(), [('event', str(self.event(text='revenue up 4%')))])

    def test_the_window_opens_a_day_before_the_tap(self):
        with self.store.connect() as db:  # an older ask: the day before the tap is the window's edge
            db.execute('UPDATE events SET occurred_at=? WHERE id=?', (at(DONE, hours=-48), self.event('ask')))
        self.done_then(minutes=30)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, hours=-24, minutes=-5), 'Q3 numbers, first take: revenue up 3%.'),
                                   slack('U0RILEY001', at(DONE, hours=-23, minutes=-55), 'Q3 numbers, final: revenue up 4%.')])
        self.app(pick='revenue up 3%').done_elsewhere_step()
        self.assertNotIn('revenue up 3%', self.calls[0])
        self.assertIn('revenue up 4%', self.calls[0])
        self.assertIsNone(self.outcome()[0])  # the pick wasn't on the page

    def test_a_message_from_before_mark_done_that_syncs_late_is_linked(self):
        self.done_then(minutes=40)  # Slack's read comes in late, with the answer from before the tap
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=-20), 'Q3 numbers: revenue up 4%, costs flat.')])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual(self.linked(), [('event', str(self.event(text='revenue up 4%')))])

    def test_other_peoples_messages_synced_together_crowd_out_no_answer(self):
        self.done_then(minutes=40)  # one late read: the answer from before the tap, and a long chat after
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=-20), 'Q3 numbers: revenue up 4%, costs flat.')]
                    + [slack('U0ANA00001', at(DONE, minutes=n), f'Chat line {n} about the offsite') for n in range(1, 21)])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual(self.linked(), [('event', str(self.event(text='revenue up 4%')))])

    def test_proof_the_graph_ties_to_them_later_is_still_found(self):
        self.done_then()
        self.commit('work-mail', [mail('own2', at(DONE, minutes=5), 'hey ana, ' + ANSWER, thread='tm2', **OWN)])
        with self.store.connect() as db:  # the graph hasn't tied that thread to Ana yet
            db.execute('DELETE FROM graph_events WHERE event_id=?', (self.event('own2'),))
        app = self.app(pick='revenue up 4%')
        app.done_elsewhere_step()
        self.assertEqual(self.calls, [])
        self.clock.move(minutes=5)
        self.build()  # it catches up: no new message, a new build
        app.done_elsewhere_step()
        self.assertEqual(self.linked(), [('event', str(self.event('own2')))])

    # turns

    def test_a_non_answer_links_nothing_and_each_message_is_judged_once(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=15), 'Lunch on Thursday?')])
        app = self.app(pick=None)
        app.done_elsewhere_step()
        app.done_elsewhere_step()
        self.assertEqual((len(self.calls), self.outcome()[0]), (1, None))
        self.assertFalse(self.link(self.event('ask')))  # the to-do's own ask is no sign of what the owner did

    def test_small_talk_cant_use_up_the_chances_of_a_real_answer(self):
        self.clock.move(minutes=10)
        self.mark_done()
        app = self.app(pick=None)
        for n, text in enumerate(['ok', 'thanks!', 'Lunch on Thursday?', 'Did you see the match?', 'Coffee at ten tomorrow?',
                                  ANSWER]):
            self.clock.move(minutes=10)
            self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=10 * n + 5), text)])
            app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 3)  # the short ones aren't judged; three turns for the rest, then the answer waits
        self.clock.move(minutes=10)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=-20), 'Sent the Q3 deck to the board this morning.')])
        app = self.app(pick='revenue up 4%')  # a restart: what was judged and the turns are kept
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 3)  # no room left in its window, also for a late sync
        self.clock.move(hours=25)  # its day and its grace are over: the final turn, kept aside, for what is left
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 4)
        self.assertIn('Q3 deck', self.calls[-1])
        self.assertNotIn('Lunch on Thursday?', self.calls[-1])  # judged already: not billed again
        self.assertEqual(self.linked(), [('event', str(self.event(text='revenue up 4%')))])

    def test_the_final_turn_runs_once_after_the_window_with_no_room_left_in_it(self):
        self.clock.move(minutes=10)
        self.mark_done()
        app = self.app(pick=None)
        for n in range(4):
            self.clock.move(minutes=10)
            self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=10 * n + 5), f'Coffee plan number {n} for the week?')])
            app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 3)
        with self.store.connect() as db:
            self.assertEqual(action_outcomes.done_judged(db, 'done-1'), (3, False))
        self.clock.move(hours=24)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, hours=23), 'Q3 numbers: revenue up 4%, costs flat.')])
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 3)  # in its grace: no turn yet
        self.clock.move(hours=1, minutes=30)  # a sync at the end of the grace, of a message from inside the day
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, hours=23, minutes=58), 'And the Q3 deck for the board, as promised.')])
        self.clock.move(minutes=20)
        app.done_elsewhere_step()
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 4)  # one final turn, then none
        self.assertIn('Q3 deck for the board', self.calls[-1])
        self.assertIn('Coffee plan number 3', self.calls[-1])
        self.assertIn('revenue up 4%', self.calls[-1])
        with self.store.connect() as db:
            self.assertEqual(action_outcomes.done_judged(db, 'done-1'), (3, True))

    def test_one_to_do_per_turn_and_a_spent_one_leaves_room_for_older_ones(self):
        older = self.store.suggest('work:q2', 'Send Ana the Q2 numbers', 'Ana asked earlier.', [self.event('ask')])['id']
        self.clock.move(minutes=5)
        self.mark_done('done-0', sid=older)
        self.clock.move(minutes=5)
        self.mark_done()
        self.clock.move(minutes=20)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), 'Lunch on Thursday?')])
        app = self.app(pick=None)
        with patch.object(action_outcomes, 'DONE_ROWS', 1):
            for _ in range(3):  # the newer tap, judged, has nothing new: it is skipped before the cap, and the older one gets its turn
                app.done_elsewhere_step()
        self.assertEqual([c.count('To-do ') for c in self.calls], [1, 1])
        self.assertIn(f'To-do {self.sid}:', self.calls[0])
        self.assertIn(f'To-do {older}:', self.calls[1])

    # the rest

    def test_slack_disconnected_during_the_window_keeps_what_it_brought_in(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        self.clock.move(minutes=20)
        self.store.accounts = [MAIL, HOME]  # Disconnect: it stops reading, what it already brought in stays
        app = self.app(pick='revenue up 4%')
        app.config['accounts'] = [MAIL, HOME]
        app.done_elsewhere_step()
        self.assertIsNone(self.outcome()[0])  # no longer one of the to-do's area's accounts: not proof any more
        self.store.accounts = ACCOUNTS
        app.config['accounts'] = list(ACCOUNTS)
        self.clock.move(minutes=10)
        self.commit('work-mail', [mail('own', at(DONE, minutes=25), 'hey ana, the Q3 sheet is attached. cheers', **OWN)])
        app.done_elsewhere_model = self.app(pick='Q3 sheet').done_elsewhere_model
        app.done_elsewhere_step()
        self.assertEqual(self.linked(), [('event', str(self.event('own')))])

    def test_with_outcomes_off_a_drafted_to_do_is_neither_linked_nor_taught(self):
        self.store.config = {'outcomes': False}
        self.drafted()
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        self.commit('work-mail', [mail('own', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual(self.store.learn_sent_elsewhere(), 0)
        self.assertEqual((self.calls, self.outcome()[0], self.lessons()), ([], None, []))

    def test_undo_and_reopen_drop_the_link_and_a_reopened_to_do_is_matched_no_more(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('own', at(DONE, minutes=1), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
        self.clock.move(minutes=2)
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertIsNotNone(self.outcome()[0])
        self.store.decide(self.sid, 'undo', '', 'undo-1', 'dashboard')
        self.assertIsNone(self.outcome()[0])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertIsNone(self.outcome()[0])  # open again: not matched
        self.mark_done('done-2')
        self.clock.move(hours=2)
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual(self.outcome()[1][0], ('decision', 'done-2'))
        self.store.decide(self.sid, 'reopen', '', 'reopen-1', 'dashboard')
        self.assertIsNone(self.outcome()[0])
        calls = len(self.calls)
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((len(self.calls), self.outcome()[0]), (calls, None))

    # what it may read: the to-do's one area, connected now

    def test_a_work_to_do_with_a_personal_account_on_it_reads_nothing(self):
        with self.store.connect() as db:  # related evidence put the owner's Personal mailbox on it
            db.execute('UPDATE suggestions SET account_ids=? WHERE id=?', (json.dumps(['work-mail', 'home-mail']), self.sid))
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        self.commit('home-mail', [mail('home', at(DONE, minutes=6), 'hey ana, ' + ANSWER, sender='Riley <riley@home.example>',
                                       to='Ana Ortiz <ana@studio.example>', labels=('SENT',), thread='th1', account='home-mail')])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))  # mixed: fails closed, at the read
        self.assertFalse(self.link(self.event(text='Here are the Q3')))  # and at the link
        self.assertFalse(self.link(self.event('home')))

    def test_an_account_on_the_to_do_that_is_disconnected_now_grants_nothing(self):
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET account_ids=? WHERE id=?', (json.dumps(['work-mail', 'old-mail']), self.sid))
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))

    # The Machine's own sends

    def job(self, status, body, message_id='', job_id='job-x', at_=None):
        other = self.store.suggest('work:' + job_id, 'Another matter for Ana', 'Ana asks.', [self.event('ask')])['id']
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id,message_id) "
                       "VALUES(?,?,'r1',?,?,?,?,'x','dashboard','',?)",
                       (job_id, other, json.dumps({'kind': 'slack', 'body': body}), status, at_ or timeutil.now(), at_ or timeutil.now(), message_id))

    def test_a_send_whose_outcome_is_uncertain_counts_as_the_machines(self):
        self.done_then()
        self.job('uncertain', ANSWER)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))

    def test_with_a_send_under_way_that_nothing_tells_apart_the_owners_messages_wait(self):
        self.done_then()
        self.job('sending', 'Sure!')
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        app = self.app(pick='revenue up 4%')
        app.done_elsewhere_step()
        self.assertEqual(self.calls, [])
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET status='sent',message_id='slack:D0ANA00001:1.0' WHERE id='job-x'")
        self.clock.move(minutes=5)
        self.build()
        app.done_elsewhere_step()
        self.assertEqual(self.linked(), [('event', str(self.event(text='revenue up 4%')))])

    def test_a_send_that_comes_back_during_the_turn_is_not_linked(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        app = self.app(pick='revenue up 4%')
        judge = app.done_elsewhere_model

        def settling(config, text):
            self.job('sent', ANSWER)  # it was the Machine's after all: known by the time of the link
            return judge(config, text)
        app.done_elsewhere_model = settling
        app.done_elsewhere_step()
        self.assertEqual((len(self.calls), self.outcome()[0]), (1, None))

    # the prompt, versions, deletion and meetings

    def test_the_whole_prompt_stays_within_its_size_and_what_doesnt_fit_waits(self):
        self.done_then(minutes=60)
        long = ' '.join(['Q3 numbers line with revenue and costs and the plan for the next quarter.'] * 18)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=n), f'Part {n}: {long}') for n in range(1, 9)])
        app = self.app(pick=None)
        app.done_elsewhere_step()
        self.assertLessEqual(len(self.calls[0]), done_elsewhere.PROMPT_CHARS)
        first = self.calls[0].count('- event ')
        self.assertTrue(0 < first < 8)
        with patch.object(done_elsewhere, 'RELOOK_SECONDS', 0):  # nothing new: the rest waits for the next look
            app.done_elsewhere_step()
        self.assertLessEqual(len(self.calls[1]), done_elsewhere.PROMPT_CHARS)
        self.assertEqual(sum(c.count('- event ') for c in self.calls[:2]) >= min(8, 2 * first), True)

    def test_the_link_keeps_the_version_judged_and_goes_with_its_message(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        answer = self.event(text='revenue up 4%')
        with self.store.connect() as db:
            db.execute('UPDATE events SET version=3 WHERE id=?', (answer,))
        self.app(pick='revenue up 4%').done_elsewhere_step()
        with self.store.connect() as db:
            links = action_outcomes.of(db, 'todo', self.sid)[0]['links']
            self.assertIn({'kind': 'event', 'id': str(answer), 'version': '3'}, links)
        config = {'database': str(Path(self.tmp.name) / 'events.sqlite'), 'accounts': ACCOUNTS}
        bundle = knowledge.collect(knowledge.StoreReader(self.store, config))
        exported = next(o for o in bundle['outcomes'] if o['id'].startswith('outcome-done_elsewhere:'))
        self.assertEqual(list(exported['source_versions'].values()), [3])  # the version judged, in the export
        with self.store.connect() as db:
            action_outcomes.forget_events(db, [answer])  # Delete permanently
        self.assertIsNone(self.outcome()[0])  # it rested on that message alone
        self.clock.move(minutes=5)
        self.commit('work-mail', [mail('own', at(DONE, minutes=20), 'hey ana, the Q3 sheet is attached. cheers', **OWN)])
        self.app(pick='Q3 sheet').done_elsewhere_step()
        self.assertEqual(self.linked(), [('event', str(self.event('own')))])

    def test_a_linked_message_deleted_at_its_source_makes_way_for_another(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1,version=version+1 WHERE id=?', (self.event(text='revenue up 4%'),))
        self.clock.move(minutes=5)
        self.commit('work-mail', [mail('own', at(DONE, minutes=20), 'hey ana, the Q3 sheet is attached. cheers', **OWN)])
        self.app(pick='Q3 sheet').done_elsewhere_step()
        self.assertEqual(self.linked(), [('event', str(self.event('own')))])

    def meeting(self, source_id, start, minutes=30, response='accepted', status='confirmed'):
        end = at(start, minutes=minutes)
        return {'account_id': 'work-mail', 'source_id': source_id, 'kind': 'calendar.event', 'occurred_at': start,
                'title': 'Call with Ana about the Q3 numbers', 'body': f'Call {source_id} on the Q3 numbers.', 'deleted': False,
                'metadata': {'start': {'dateTime': start}, 'end': {'dateTime': end}, 'end_at': end, 'status': status,
                             'attendees': [{'email': 'riley@studio.example', 'self': True, 'responseStatus': response},
                                           {'email': 'ana@studio.example', 'responseStatus': 'accepted'}]}}

    def test_a_meeting_counts_only_once_it_ended_and_not_when_declined_or_canceled(self):
        self.done_then(minutes=50)
        self.commit('work-mail', [self.meeting('declined', at(DONE, minutes=-30), response='declined'),
                                  self.meeting('canceled', at(DONE, minutes=-20), status='cancelled'),
                                  self.meeting('running', at(DONE, minutes=40), minutes=60),
                                  self.meeting('held', at(DONE, minutes=5))])
        self.link_to(self.event('ask'), ['declined', 'canceled', 'running', 'held'], at(DONE, minutes=5))
        self.app(pick='Call held').done_elsewhere_step()
        self.assertEqual(len(self.calls), 1)
        for gone in ('Call declined', 'Call canceled', 'Call running'):
            self.assertNotIn(gone, self.calls[0])
        self.assertEqual(self.linked(), [('event', str(self.event('held')))])

    def test_a_meeting_still_going_is_refused_by_the_store_too(self):
        self.done_then(minutes=50)
        self.commit('work-mail', [self.meeting('running', at(DONE, minutes=40), minutes=60)])
        self.assertFalse(self.link(self.event('running')))

    # the handled check and the owner's taps

    def test_a_handled_check_turn_never_closes_a_to_do_the_owner_marked_done_and_undid_meanwhile(self):
        self.drafted()
        self.commit('work-slack', [slack('U0ANA00001', at(DONE, minutes=-15), 'Lee sent me the Q3 numbers already, all good.')])
        app = self.app()
        answer = self.event(text='Lee sent me')

        def owner_taps_meanwhile(config, text):
            self.calls.append(text)
            self.mark_done('done-x')
            self.store.decide(self.sid, 'undo', '', 'undo-x', 'dashboard')
            return json.dumps([{'todo': self.sid, 'state': 'done', 'event_id': answer, 'reason': 'Lee sent them already'}])
        app.handled_check_model = owner_taps_meanwhile
        self.assertEqual(app.handled_step(), 0)
        self.assertEqual(len(self.calls), 1)  # the check read it open, and its turn ran
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0], 'prepared')

    def test_an_outcome_on_a_private_conversation_stays_out_of_the_export(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=18), ANSWER)])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        config = {'database': str(Path(self.tmp.name) / 'events.sqlite'), 'accounts': ACCOUNTS}
        bundle = knowledge.collect(knowledge.StoreReader(self.store, config))
        self.assertEqual([o['judged_by'] for o in bundle['outcomes'] if o['id'].startswith('outcome-done_elsewhere:')], ['model:done_elsewhere'])
        answer = self.event(text='revenue up 4%')
        with self.store.connect() as db:
            shared_graph.ensure(db)
            meta = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (answer,)).fetchone()[0])
            db.execute("INSERT INTO share_threads(thread,verdict,hand,event_id,at) VALUES(?,'sensitive',NULL,?,?)",
                       (shared_graph.thread_of('slack.message', meta, answer), answer, timeutil.now()))
        bundle = knowledge.collect(knowledge.StoreReader(self.store, config))
        self.assertEqual([o for o in bundle['outcomes'] if o['id'].startswith('outcome-done_elsewhere:')], [])
        self.assertEqual(bundle['left_out'].get('private_outcomes'), 1)


    # round 3: accounts that change under a turn, group DMs, crowd-out, turns, notes, attendance, the retry

    def config_file(self, accounts):
        path = Path(self.tmp.name) / 'config.json'
        onboarding.save(path, {'accounts': accounts})
        return path

    def test_a_disconnect_saved_while_a_turn_waits_drops_it_before_the_model(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        app = self.app(pick='revenue up 4%')
        app.config_path = self.config_file(ACCOUNTS)
        page = app.done_elsewhere_page

        def disconnected_meanwhile(db, row, accounts):
            built = page(db, row, accounts)
            onboarding.disconnect(app.config_path, 'work-slack')  # a source that leaves only with a restart: still running
            return built
        app.done_elsewhere_page = disconnected_meanwhile
        self.assertEqual(app.done_elsewhere_step(), 0)
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))  # never asked
        with self.store.connect() as db:
            self.assertEqual(action_outcomes.done_judged(db, 'done-1'), (0, False))  # nothing spent on it
        app.done_elsewhere_page = page
        self.clock.move(minutes=5)
        app.done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))  # its account left the running list at once

    def test_an_area_change_during_the_model_call_saves_nothing(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        app = self.app(pick='revenue up 4%')
        app.config_path = self.config_file(ACCOUNTS)
        judge = app.done_elsewhere_model

        def moved_meanwhile(config, text):
            onboarding.save(app.config_path, {'accounts': [{**SLACK, 'boundary': 'personal:Home'}, MAIL, HOME]})
            return judge(config, text)
        app.done_elsewhere_model = moved_meanwhile
        app.done_elsewhere_step()
        self.assertEqual((len(self.calls), self.outcome()[0]), (1, None))

    def test_any_change_of_the_accounts_during_the_model_call_drops_the_turn(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        app = self.app(pick='revenue up 4%')
        app.config_path = self.config_file(ACCOUNTS)
        judge = app.done_elsewhere_model

        def disconnected_meanwhile(config, text):
            onboarding.disconnect(app.config_path, 'home-mail')  # what the turn read was granted by other accounts than now
            return judge(config, text)
        app.done_elsewhere_model = disconnected_meanwhile
        app.done_elsewhere_step()
        self.assertEqual((len(self.calls), self.outcome()[0]), (1, None))

    def test_a_retry_after_a_disconnect_is_never_sent(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        app = self.app()
        app.config_path = self.config_file(ACCOUNTS)

        def unreadable_then_disconnected(config, text):
            self.calls.append(text)
            onboarding.disconnect(app.config_path, 'work-slack')
            return 'not json'
        app.done_elsewhere_model = unreadable_then_disconnected
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 1)  # the retry was dropped before it went out

    def group_dm(self, writer):
        group = {'id': 'G0ALEX0001', 'name': 'mpdm-ana--jo-1', 'type': 'mpdm'}
        self.store.commit_page('work-slack', {'channels': [DM, group]},
                               [slack(writer, at(DONE, minutes=-90), 'Team lunch on Friday?', channel=group)])
        self.build()
        app = self.app()
        app.config['accounts'] = [SLACK]
        with self.store.connect() as db:
            ana = db.execute("SELECT node_id FROM graph_identifiers WHERE identifier='slack:U0ANA00001'").fetchone()[0]
            return [c for _, c, _ in handled_check.shared_conversations(db, [ana], app.slack_channels())]

    def test_a_group_dm_named_after_another_ana_is_no_conversation_with_this_one(self):
        self.assertNotIn('G0ALEX0001', self.group_dm('U0ANALEE01'))  # another Ana's group: her first name alone ties nothing

    def test_a_group_dm_she_wrote_in_is_a_conversation_with_her(self):
        self.assertIn('G0ALEX0001', self.group_dm('U0ANA00001'))

    def test_a_first_name_two_people_share_brings_in_neither(self):
        self.commit('work-mail', [mail('lee', at(DONE, minutes=-90), 'Morning! The offsite agenda is attached.',
                                       sender='Ana Lee <ana.lee@studio.example>', thread='tl1')])
        with self.store.connect() as db:
            self.assertEqual(handled_check.named_people(db, 'Ana asked for the Q3 numbers'), [])  # Ana Ortiz or Ana Lee
            lee = 'email:ana.lee@studio.example'
            self.assertEqual(handled_check.named_people(db, 'Lee asked for the Q3 numbers'), [])  # a last name: no first name fits
            self.assertEqual(handled_check.only_person(db, 'Ana Lee'), lee)  # the full name fits one

    def test_only_a_word_some_name_begins_with_is_looked_up_with_the_same_people_found(self):
        self.commit('work-mail', [mail(f'n{n}', at(DONE, minutes=-90 - n), 'Morning!', sender=f'{name} <p{n}@studio.example>', thread=f'n{n}')
                                  for n, name in enumerate(("José O'Neil", "O'Hara Quinn", '"Lind, Mia"', 'Zoë van Dam', 'Kim Lee (Initech)', 'Bo-Lin Wu', 'EXT Mona Berg'))])
        words = ("Reply about the Contract with Jose", "Ask O'Hara for the Invoice", 'Send Mia the Plan', 'Call Zoë and Zoe', 'Lind and Initech Report',
                 'Kim reviews Bo-Lin and Ana', 'Van Dam, Wu, Quinn', 'Ask Mona', 'Nothing here')
        with self.store.connect() as db:
            with patch.object(handled_check, 'first_names', lambda db, words: list(words)):  # each word looked up, as before
                before = [handled_check.named_people(db, text) for text in words]
            looked, find = [], handled_check.graph.find
            with patch.object(handled_check.graph, 'find', lambda db, name, **more: looked.append(name) or find(db, name, **more)):
                self.assertEqual([handled_check.named_people(db, text) for text in words], before)
            asked = []
            db.set_trace_callback(asked.append)
            firsts = set(handled_check.first_names(db, dict.fromkeys(handled_check.NAMED.findall('\n'.join(words)))))  # for all in one go, as a round does
            db.set_trace_callback(None)
            self.assertEqual(len(asked), 1)
            with patch.object(handled_check, 'first_names', side_effect=AssertionError('read again')):
                self.assertEqual([handled_check.named_people(db, text, firsts=firsts) for text in words], before)
            self.assertGreater(sum(map(bool, before)), 3)
            self.assertFalse({'Reply', 'Contract', 'Invoice', 'Report', 'Initech', 'Nothing'} & set(looked), 'no name begins with these')

    def test_many_messages_of_others_crowd_out_no_answer_past_the_rows_read(self):
        self.done_then(minutes=60)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=-20), 'Q3 numbers: revenue up 4%, costs flat.')]
                    + [slack('U0ANA00001', at(DONE, minutes=n), f'Chat line {n} about the offsite') for n in range(1, 21)])
        app = self.app(pick='revenue up 4%')
        with patch.object(newer_messages, 'WINDOW_ROWS', 4), patch.object(handled_check, 'WINDOW_ROWS', 4), patch.object(promise_checks, 'WINDOW_ROWS', 4):
            for _ in range(8):
                app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 1)  # the passes before read past what was ruled out, no turn spent
        self.assertEqual(self.linked(), [('event', str(self.event(text='revenue up 4%')))])

    def test_a_turn_is_spent_before_the_model_and_a_crash_buys_no_more(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        app = self.app()

        def crashing(config, text):
            self.calls.append(text)
            raise OSError('the model went away')
        app.done_elsewhere_model = crashing
        with patch.object(done_elsewhere, 'RELOOK_SECONDS', 0):
            for _ in range(6):
                app.done_elsewhere_step()
        self.assertEqual(len(self.calls), done_elsewhere.TURNS)
        with self.store.connect() as db:
            self.assertEqual(action_outcomes.done_judged(db, 'done-1'), (done_elsewhere.TURNS, False))

    def test_a_deleted_message_gives_no_turn_back(self):
        self.done_then()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), 'Lunch on Thursday?')])
        self.app(pick=None).done_elsewhere_step()
        with self.store.connect() as db:
            action_outcomes.forget_events(db, [self.event(text='Lunch on Thursday')])
            self.assertEqual(action_outcomes.done_judged(db, 'done-1'), (1, False))

    def notes(self, source_id, end):
        return {'account_id': 'work-mail', 'source_id': source_id, 'kind': 'google_meet.notes', 'occurred_at': at(DONE, minutes=5),
                'title': 'Q3 review with Ana', 'body': f'Notes {source_id}: Riley walked Ana through the Q3 numbers.', 'deleted': False,
                'metadata': {'start_at': at(DONE, minutes=5), 'end_at': end}}

    def test_removing_the_notes_takes_their_outcome_and_a_gone_proof_is_never_shown(self):
        self.done_then(minutes=60)
        self.commit('work-mail', [self.notes('n1', at(DONE, minutes=35))])
        notes = self.event('n1')
        self.assertTrue(self.link(notes))
        with self.store.connect() as db:
            store_events.save_meeting_notes(db, ('remove', notes))
        self.assertIsNone(self.outcome()[0])  # in the same transaction as the removal
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), ANSWER)])
        self.assertTrue(self.link(self.event(text='revenue up 4%')))
        with self.store.connect() as db:  # gone some other way, before any cleanup: no reader shows it
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.event(text='revenue up 4%'),))
            self.assertEqual(action_outcomes.of(db, 'todo', self.sid), [])
        config = {'database': str(Path(self.tmp.name) / 'events.sqlite'), 'accounts': ACCOUNTS}
        bundle = knowledge.collect(knowledge.StoreReader(self.store, config))
        self.assertEqual([o for o in bundle['outcomes'] if o['id'].startswith('outcome-done_elsewhere:')], [])

    def test_an_invite_never_answered_shows_nothing_and_notes_wait_for_their_end(self):
        self.done_then(minutes=50)
        self.commit('work-mail', [self.meeting('unanswered', at(DONE, minutes=-20), response='needsAction'),
                                  self.notes('n-later', at(DONE, minutes=90)), self.notes('n-done', at(DONE, minutes=35))])
        self.link_to(self.event('ask'), ['unanswered', 'n-later', 'n-done'], at(DONE, minutes=5))
        self.app(pick='Notes n-done').done_elsewhere_step()
        self.assertNotIn('Call unanswered', self.calls[0])
        self.assertNotIn('Notes n-later', self.calls[0])  # the call it took notes of is still going
        self.assertEqual(self.linked(), [('event', str(self.event('n-done')))])
        self.assertFalse(self.link(self.event('unanswered')))
        self.assertFalse(self.link(self.event('n-later')))
        organized = self.meeting('organized', at(DONE, minutes=-40), response='needsAction')
        organized['metadata']['organizer'] = {'email': 'riley@studio.example', 'self': True}
        self.assertTrue(action_outcomes.done_meeting_held(organized))

    def test_the_retry_stays_within_the_prompt_size_too(self):
        self.done_then(minutes=60)
        long = ' '.join(['Q3 numbers line with revenue and costs and the plan for the next quarter.'] * 18)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=n), f'Part {n}: {long}') for n in range(1, 9)])
        app = self.app()

        with self.store.connect() as db, patch.object(done_elsewhere, 'PROMPT_CHARS', 10 ** 6):
            whole = len(app.done_elsewhere_page(db, action_outcomes.marked_done(db)[0], ACCOUNTS)[0])
        cap = whole + len(model_reply.AGAIN) - 1  # everything fits once, not with the retry's words

        def unreadable(config, text):
            self.calls.append(text)
            return 'not json'
        app.done_elsewhere_model = unreadable
        with patch.object(done_elsewhere, 'PROMPT_CHARS', cap):
            app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 2)
        self.assertTrue(self.calls[1].endswith(model_reply.AGAIN))
        for prompt in self.calls:
            self.assertLessEqual(len(prompt), cap)


if __name__ == '__main__':
    unittest.main()
