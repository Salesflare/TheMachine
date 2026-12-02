"""Done elsewhere (2026-12-02): an owner often taps Mark done for something they did in another app. Mark done stays
instant; for a day after it, what the syncs bring in is matched to the to-do passively, and what shows what the owner
did is linked as its outcome (machine/app/done_elsewhere.py, voices.link_done). Their own answer on the draft's
channel also teaches the next drafts. Made-up people and data, no live calls."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import graph
import machine.main as machine_main
import model_service
import shared_graph
import timeutil
from machine.export import knowledge
from machine.sources import slack as slack_source
from machine.store import voices
from pinned import pinned
import datetime as dt

SLACK = {'id': 'work-slack', 'service': 'slack', 'transport': 'maton', 'user_id': 'U0RILEY001', 'slack_host': 'studio.slack.com',
         'boundary': 'work:Studio'}
MAIL = {'id': 'work-mail', 'service': 'gmail', 'email': 'riley@studio.example', 'boundary': 'work:Studio'}
DM = {'id': 'D0ANA00001', 'name': 'DM U0ANA00001', 'type': 'dm'}
ASKED = '2026-11-09T08:00:00+00:00'
DONE = '2026-11-09T10:30:00+00:00'  # Mark done
DRAFT = {'kind': 'email', 'label': 'Send', 'account_id': 'work-mail', 'thread_id': 'tm1', 'to': ['ana@studio.example'],
         'subject': 'Re: Q3 numbers', 'body': 'Dear Ana,\n\nPlease find the Q3 numbers below.\n\nKind regards', 'revision': 'r1'}


def at(stamp, **delta):
    return (dt.datetime.fromisoformat(stamp) + dt.timedelta(**delta)).isoformat()


def ts(stamp):
    return f"{dt.datetime.fromisoformat(stamp).timestamp():.6f}"


def slack(user, stamp, text, channel=DM):
    return slack_source.slack_event(SLACK, channel, {'type': 'message', 'ts': ts(stamp), 'user': user, 'text': text})


def mail(source_id, stamp, body, sender='Ana Ortiz <ana@studio.example>', to='Riley <riley@studio.example>', labels=('INBOX',), thread='tm1'):
    return {'account_id': 'work-mail', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': stamp, 'title': 'Re: Q3 numbers',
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
        self.store.accounts = [SLACK, MAIL]
        with self.store.connect() as db:
            graph.ensure(db)
            db.execute('INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)',
                       ('slack:U0ANA00001', 'Ana Ortiz', 'ana@studio.example', ASKED))
        self.commit('work-mail', [mail('ask', ASKED, 'Can you send me the Q3 numbers before Friday?')])
        self.commit('work-slack', [slack('U0ANA00001', at(ASKED, minutes=-60), 'Morning!')])
        self.sid = self.store.suggest('work:q3', 'Send Ana the Q3 numbers', 'Ana asks for them.', [self.event('ask')])['id']
        self.calls = []

    # helpers

    def commit(self, account, events):
        self.store.commit_page(account, {}, events)
        with self.store.connect() as db:
            graph.build(db, {'accounts': [SLACK, MAIL]}, timeutil.now())

    def event(self, source_id=None, text=None):
        with self.store.connect() as db:
            if source_id:
                return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]
            return next(r['id'] for r in db.execute('SELECT id,body FROM events ORDER BY id') if text in (r['body'] or ''))

    def drafted(self):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(DRAFT), self.sid))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,'d','j1','done',?,?)",
                       (self.sid, at(ASKED, minutes=30), at(ASKED, minutes=30)))

    def app(self, pick=None):
        """The App, its judge a stand-in that records each page and picks the message with this text (None: none)."""
        app = object.__new__(machine_main.App)
        app.store = self.store
        app.config = {'accounts': [SLACK, MAIL], 'review_worker': {'enabled': True},
                      'openclaw_config': str(Path(self.tmp.name) / 'no-openclaw.json')}

        def judge(config, text):
            self.calls.append(text)
            event = self.event(text=pick) if pick else None
            return json.dumps([{'todo': self.sid, 'event_id': event, 'reason': 'Answered in Slack' if event else ''}])
        app.done_elsewhere_model = judge
        return app

    def mark_done(self, decision='done-1'):
        with patch.object(model_service, 'run', side_effect=AssertionError('no model at the tap')):
            self.app().action('decide', {'suggestion_id': self.sid, 'choice': 'complete', 'decision_id': decision, 'feedback': ''}, owner_dashboard=True)

    def outcome(self):
        with self.store.connect() as db:
            row = db.execute("SELECT * FROM outcomes WHERE suggestion_id=? AND id LIKE 'done_elsewhere:%'", (self.sid,)).fetchone()
            links = [tuple(r) for r in db.execute('SELECT kind,id FROM outcome_links WHERE outcome_id=? ORDER BY kind', (row['id'],))] if row else []
        return (dict(row), links) if row else (None, [])

    def lessons(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute("SELECT after_body FROM draft_edits WHERE suggestion_id=? AND source='elsewhere'", (self.sid,))]

    # the cases

    def test_mark_done_is_instant_and_a_slack_reply_is_linked_to_a_mail_to_do_afterwards(self):
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))  # nothing looked up or judged at the tap
        self.clock.move(minutes=20)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=15), 'Lunch on Thursday?'),
                                   slack('U0RILEY001', at(DONE, minutes=18), 'Here are the Q3 numbers: revenue up 4%, costs flat.'),
                                   slack('U0ANA00001', at(DONE, minutes=19), 'Thanks a lot!')])
        app = self.app(pick='revenue up 4%')
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 1)  # one turn, the to-do's candidates together
        self.assertIn('revenue up 4%', self.calls[0])
        self.assertIn('Lunch on Thursday?', self.calls[0])
        self.assertNotIn('Thanks a lot!', self.calls[0])  # Ana's own message shows nothing the owner did
        row, links = self.outcome()
        answer = self.event(text='revenue up 4%')
        self.assertEqual((row['kind'], row['judged_by'], row['certainty'], row['note']), ('done', 'model:done_elsewhere', 'likely', 'Answered in Slack'))
        self.assertEqual(links, [('decision', 'done-1'), ('event', str(answer))])
        self.assertEqual(self.lessons(), [])  # a Slack message doesn't teach an email draft
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 1)  # linked: no more turns

    def test_a_message_the_owner_didnt_write_is_never_judged_even_by_a_judge_that_would_pick_it(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=20)
        self.commit('work-slack', [slack('U0ANA00001', at(DONE, minutes=5), 'Here are the Q3 numbers: revenue up 4%, costs flat.'),
                                   slack('U0RILEY001', at(DONE, minutes=6), 'ok')])  # Ana's own, and a word of theirs
        for pick in ('revenue up 4%', 'ok'):
            self.app(pick=pick).done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))  # the code's filter: no page at all

    def test_a_teammates_message_is_no_sign_of_what_the_owner_did(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=20)
        self.commit('work-mail', [mail('lee', at(DONE, minutes=5), 'Hi Ana, here are the Q3 numbers: revenue up 4%, costs flat.',
                                       sender='Lee Park <lee@studio.example>')])
        app = self.app(pick='revenue up 4%')
        app.teammate_addresses = lambda: [{'email': 'lee@studio.example', 'name': 'Lee Park'}]
        app.done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))

    def test_a_deleted_message_is_not_judged_or_linked(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=20)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), 'Here are the Q3 numbers: revenue up 4%, costs flat.')])
        answer = self.event(text='revenue up 4%')
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (answer,))
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))
        self.assertFalse(self.store.link_done_elsewhere(self.sid, 'done-1', answer, 'Answered in Slack'))

    def test_slack_disconnected_during_the_window_keeps_what_it_brought_in(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), 'Here are the Q3 numbers: revenue up 4%, costs flat.')])
        self.clock.move(minutes=20)
        self.store.accounts = [MAIL]  # Disconnect: it stops reading, what it already brought in stays
        app = self.app(pick='revenue up 4%')
        app.config['accounts'] = [MAIL]
        app.done_elsewhere_step()
        self.assertEqual(self.outcome()[1][1], ('event', str(self.event(text='revenue up 4%'))))

    def test_a_non_answer_links_nothing_and_each_message_is_judged_once(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=20)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=15), 'Lunch on Thursday?')])
        app = self.app(pick=None)
        app.done_elsewhere_step()
        app.done_elsewhere_step()
        self.assertEqual((len(self.calls), self.outcome()[0]), (1, None))
        # the to-do's own ask is no sign of what the owner did: never linked
        self.assertFalse(self.store.link_done_elsewhere(self.sid, 'done-1', self.event('ask'), 'Answered'))

    def test_a_reply_25_hours_after_mark_done_is_not_linked(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(hours=25)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, hours=25), 'Here are the Q3 numbers: revenue up 4%.')])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))
        self.clock.move(hours=2)
        with self.store.connect() as db:  # past the window and its late hours, the tap isn't looked at any more
            self.assertEqual(self.store.marked_done(db), [])

    def test_a_message_written_just_before_the_window_ends_and_synced_after_it_is_linked(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(hours=24, minutes=10)  # both come in 24 h 10 min after the tap
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, hours=23, minutes=50), 'Q3 numbers: revenue up 4%, costs flat.'),
                                   slack('U0RILEY001', at(DONE, hours=24, minutes=5), 'And the Q4 plan follows next week.')])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertNotIn('Q4 plan', self.calls[0])  # written past the day
        self.assertEqual(self.outcome()[1][1], ('event', str(self.event(text='revenue up 4%'))))

    def test_the_window_opens_a_day_before_the_tap(self):
        with self.store.connect() as db:  # an older ask: the day before the tap is the window's edge
            db.execute('UPDATE events SET occurred_at=? WHERE id=?', (at(DONE, hours=-48), self.event('ask')))
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=30)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, hours=-24, minutes=-5), 'Q3 numbers, first take: revenue up 3%.'),
                                   slack('U0RILEY001', at(DONE, hours=-23, minutes=-55), 'Q3 numbers, final: revenue up 4%.')])
        self.app(pick='revenue up 3%').done_elsewhere_step()
        self.assertNotIn('revenue up 3%', self.calls[0])
        self.assertIn('revenue up 4%', self.calls[0])
        self.assertIsNone(self.outcome()[0])  # the pick wasn't on the page

    def test_other_peoples_messages_synced_together_crowd_out_no_answer(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=40)  # one late read: the answer from before the tap, and a long chat after
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=-20), 'Q3 numbers: revenue up 4%, costs flat.')]
                    + [slack('U0ANA00001', at(DONE, minutes=n), f'Chat line {n} about the offsite') for n in range(1, 21)])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual(self.outcome()[1][1], ('event', str(self.event(text='revenue up 4%'))))

    def test_small_talk_spends_no_turns_and_a_late_answer_from_before_the_tap_is_still_judged(self):
        self.clock.move(minutes=10)
        self.mark_done()
        app = self.app(pick=None)
        for n, text in enumerate(['ok', 'thanks!', 'Lunch on Thursday?', 'Did you see the match?', 'Coffee at ten tomorrow?', 'Back at five.']):
            self.clock.move(minutes=10)
            self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=10 * n + 5), text)])
            app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 3)  # the short ones aren't judged; three turns for the rest
        self.assertFalse(any('Back at five' in c for c in self.calls))  # past its turns
        self.clock.move(minutes=10)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=-20), 'Q3 numbers: revenue up 4%, costs flat.')])
        app.done_elsewhere_model = self.app(pick='revenue up 4%').done_elsewhere_model
        app.done_elsewhere_step()
        self.assertEqual(len(self.calls), 4)
        self.assertNotIn('Back at five', self.calls[-1])  # only what was written before the tap, past the turns
        self.assertEqual(self.outcome()[1][1], ('event', str(self.event(text='revenue up 4%'))))

    def test_a_send_for_another_to_do_to_the_same_person_is_not_the_owners(self):
        other = self.store.suggest('work:q4', 'Send Ana the Q4 plan', 'Ana asks for it.', [self.event('ask')])['id']
        body = 'Hi Ana, here is the Q4 plan you asked for, with the dates.'
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id,message_id) "
                       "VALUES('job-q4',?,'r1',?,'sent',?,?,'x','dashboard','','')",
                       (other, json.dumps({'kind': 'email', 'to': ['ana@studio.example'], 'body': body}), DONE, DONE))
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=20)
        self.commit('work-mail', [mail('q4', at(DONE, minutes=5), body, thread='tm4', **OWN)])
        self.app(pick='Q4 plan').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))

    def test_meeting_notes_are_judged_and_transcripts_are_not(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=60)
        events = [{'account_id': 'work-mail', 'source_id': f'{kind}-1', 'kind': f'google_meet.{kind}', 'occurred_at': at(DONE, minutes=30),
                   'title': 'Q3 review with Ana', 'body': f'The {kind}: Riley walked Ana through the Q3 numbers.', 'deleted': False, 'metadata': {}}
                  for kind in ('notes', 'transcript')]
        self.commit('work-mail', events)
        with self.store.connect() as db:
            ana = db.execute('SELECT node_id FROM graph_events WHERE event_id=? AND direct=1', (self.event('ask'),)).fetchall()
            db.executemany('INSERT OR IGNORE INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)',
                           [(n[0], self.event(f'{kind}-1'), at(DONE, minutes=30)) for n in ana for kind in ('notes', 'transcript')])
        self.app(pick=None).done_elsewhere_step()
        self.assertIn('The notes:', self.calls[0])
        self.assertNotIn('The transcript:', self.calls[0])

    def test_a_spent_to_do_leaves_room_for_older_ones(self):
        older = self.store.suggest('work:q2', 'Send Ana the Q2 numbers', 'Ana asked earlier.', [self.event('ask')])['id']
        self.clock.move(minutes=5)
        with patch.object(model_service, 'run', side_effect=AssertionError('no model at the tap')):
            self.app().action('decide', {'suggestion_id': older, 'choice': 'complete', 'decision_id': 'done-0', 'feedback': ''}, owner_dashboard=True)
        self.clock.move(minutes=5)
        self.mark_done()
        self.clock.move(minutes=20)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=5), 'Lunch on Thursday?')])
        app = self.app(pick=None)
        with patch.object(voices, 'DONE_ROWS', 1):
            for _ in range(3):  # the newer tap, judged, has nothing new: it is skipped before the cap, and the older one gets its look
                app.done_elsewhere_step()
        self.assertEqual([c.count('To-do ') for c in self.calls], [1, 1])
        self.assertIn(f'To-do {self.sid}:', self.calls[0])
        self.assertIn(f'To-do {older}:', self.calls[1])

    def test_with_outcomes_off_nothing_is_looked_up_linked_or_taught(self):
        self.store.config = {'outcomes': False}
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('own', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
        self.clock.move(minutes=10)
        looks = []
        real = voices.own_answer
        with patch.object(voices, 'own_answer', side_effect=lambda *a, **k: looks.append(1) or real(*a, **k)):
            self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((looks, self.calls, self.outcome()[0], self.lessons()), ([], [], None, []))

    def test_the_rule_looks_at_a_to_do_again_only_once_something_new_came_in(self):
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('fw', at(DONE, minutes=5), 'lee, can you check these?', sender=OWN['sender'], to='Lee <lee@studio.example>', labels=('SENT',))])
        looks = []
        real = voices.own_answer
        with patch.object(voices, 'own_answer', side_effect=lambda *a, **k: looks.append(1) or real(*a, **k)):
            self.store.own_answers_after_done()
            self.store.own_answers_after_done()
            self.assertEqual(len(looks), 1)  # nothing new: not looked at again
            self.commit('work-mail', [mail('own', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
            self.assertEqual(self.store.own_answers_after_done(), [self.sid])
        self.assertEqual(len(looks), 2)

    def test_a_message_from_before_mark_done_that_syncs_late_is_linked(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=40)  # Slack's read comes in late, with the answer from before the tap
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=-20), 'Q3 numbers: revenue up 4%, costs flat.')])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual(self.outcome()[1][1], ('event', str(self.event(text='revenue up 4%'))))

    def test_the_owners_own_answer_to_the_draft_is_linked_without_a_model_and_teaches(self):
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('fw', at(DONE, minutes=5), 'lee, can you check these?', sender=OWN['sender'], to='Lee <lee@studio.example>', labels=('SENT',)),
                                  mail('own', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
        self.clock.move(minutes=10)
        app = self.app(pick=None)
        self.assertEqual(app.done_elsewhere_step(), 1)
        self.assertEqual(self.calls, [])  # plain lookups only
        row, links = self.outcome()
        self.assertEqual((row['judged_by'], row['certainty'], row['note']), ('rule:own_answer', 'proven', 'Answered in the email thread'))
        self.assertEqual([k for k, _ in links], ['decision', 'draft_edit', 'event'])
        self.assertEqual(self.lessons(), ['hey ana, revenue up 4%, costs flat. cheers'])  # not the forward to Lee
        self.assertIn('They wrote this themselves instead: hey ana', self.store.style_text(self.sid))

    def test_the_three_day_rule_no_longer_teaches_a_to_do_marked_done(self):
        self.drafted()
        self.commit('work-mail', [mail('own', at(ASKED, hours=2), 'hey ana, revenue up 4%. cheers', **OWN)])
        self.clock.move(hours=50)  # two days later the owner marks it done
        self.mark_done()
        self.clock.move(minutes=10)
        self.assertEqual(self.store.learn_sent_elsewhere(), 0)
        self.app(pick=None).done_elsewhere_step()
        self.assertEqual((self.lessons(), self.outcome()[0]), ([], None))  # the answer was two days before the tap

    def test_a_judges_pick_in_another_thread_is_linked_but_teaches_nothing(self):
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('own2', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', thread='tm2', **OWN)])
        self.clock.move(minutes=10)
        self.app(pick='revenue up 4%').done_elsewhere_step()
        row, links = self.outcome()
        self.assertEqual((row['judged_by'], [k for k, _ in links]), ('model:done_elsewhere', ['decision', 'event']))
        self.assertEqual(self.lessons(), [])

    def test_a_to_do_without_a_draft_gets_its_outcome_but_teaches_nothing(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('own', at(DONE, minutes=8), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
        self.clock.move(minutes=10)
        self.app(pick='revenue up 4%').done_elsewhere_step()
        row, links = self.outcome()
        self.assertEqual([k for k, _ in links], ['decision', 'event'])
        self.assertEqual(self.lessons(), [])

    def test_undo_and_reopen_drop_the_link_and_a_reopened_to_do_is_matched_no_more(self):
        self.drafted()
        self.clock.move(minutes=10)
        self.mark_done()
        self.commit('work-mail', [mail('own', at(DONE, minutes=1), 'hey ana, revenue up 4%, costs flat. cheers', **OWN)])
        self.clock.move(minutes=2)
        self.app().done_elsewhere_step()
        self.assertIsNotNone(self.outcome()[0])
        self.store.decide(self.sid, 'undo', '', 'undo-1', 'dashboard')
        self.assertEqual((self.outcome()[0], self.lessons()), (None, []))  # the link and its lesson go
        self.app().done_elsewhere_step()
        self.assertIsNone(self.outcome()[0])  # open again: not matched (the handled check reads open ones)
        self.mark_done('done-2')
        self.clock.move(hours=2)
        self.app().done_elsewhere_step()
        self.assertEqual(self.outcome()[1][0], ('decision', 'done-2'))
        self.store.decide(self.sid, 'reopen', '', 'reopen-1', 'dashboard')
        self.assertEqual((self.outcome()[0], self.lessons()), (None, []))
        self.app(pick='revenue up 4%').done_elsewhere_step()
        self.assertEqual((self.calls, self.outcome()[0]), ([], None))

    def test_an_outcome_on_a_private_conversation_stays_out_of_the_export(self):
        self.clock.move(minutes=10)
        self.mark_done()
        self.clock.move(minutes=20)
        self.commit('work-slack', [slack('U0RILEY001', at(DONE, minutes=18), 'Here are the Q3 numbers: revenue up 4%, costs flat.')])
        self.app(pick='revenue up 4%').done_elsewhere_step()
        config = {'database': str(Path(self.tmp.name) / 'events.sqlite'), 'accounts': [SLACK, MAIL]}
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


if __name__ == '__main__':
    unittest.main()
