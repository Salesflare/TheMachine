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
        with self.store.connect() as db:  # also not when asked directly
            self.assertEqual(self.store.marked_done(db), [])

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
