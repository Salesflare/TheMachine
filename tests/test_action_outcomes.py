"""Outcomes with proof (machine/store/action_outcomes.py): "sent as written" is stored only when the approved words hash
the same as the words that went out and no edit by a person sits on the chain back to the Machine's draft; an edit
gives sent_after_edit; anything else is unknown. Every state an outbox job passed through is kept. A reply, a bounce,
a close and a kept promise each get their own kind, linked to the job and the message that showed it. No row means
unknown. Deletes reach the links. No live sends or reads: a fake outbox, collected messages."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.people import bounces
from machine import timeutil
from seams import patch_everywhere  # noqa: E402
from test_follow_ups import FakeOutbox, GMAIL
import machine.main as machine_main
import machine.sources.gmail as machine_sources_gmail
from machine.store import action_outcomes, proposals
from machine.store.decisions import draft_saved
from machine.sources import reading as sources
from machine import talk_live

T0 = '2026-10-19T09:00:00+00:00'


def mail(source_id, at, who='Sam Rivera <sam@client.example>', thread='T', **meta):
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at, 'title': 'Pilot',
            'body': 'About the pilot: ' + source_id, 'deleted': False,
            'metadata': {'from': who, 'to': 'owner@example.com', 'thread_id': thread, 'labels': ['INBOX'],
                         'message-id': f'<{source_id}@mail.example>', **meta}}


def named(action):
    """A draft with the revision the code gives it (next_actions: a hash of the rest)."""
    action = {k: v for k, v in action.items() if k != 'revision'}
    return {**action, 'revision': action_outcomes.revision_hash(action)}


DRAFT = named({'kind': 'email', 'account_id': 'work', 'from': 'owner@example.com', 'to': ['sam@client.example'], 'subject': 'Re: Pilot',
               'body': 'Hi Sam, here it is.', 'thread_id': 'T'})


class Outbox(FakeOutbox):
    def __init__(self, case):
        super().__init__()
        self.case = case

    def send(self, action, job):
        self.case.at('2026-10-19T09:06:00+00:00')
        return super().send(action, job)


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.clock = patch_everywhere(timeutil, 'now', return_value='2026-10-19T08:00:00+00:00')
        self.clock.start()
        self.addCleanup(lambda: self.clock.stop())
        unread = patch.object(machine_sources_gmail.Gmail, 'get', side_effect=sources.SourceError('offline'))  # never a live read
        unread.start()
        self.addCleanup(unread.stop)
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [mail('in1', '2026-10-19T07:50:00+00:00')])
        with self.store.connect() as db:
            first = db.execute("SELECT id FROM events WHERE source_id='in1'").fetchone()[0]
        self.sid = self.store.suggest('reply-sam', 'Reply to Sam', 'Answer about the pilot', [first])['id']
        self.transport = Outbox(self)

    def at(self, stamp):
        self.clock.stop()
        self.clock = patch_everywhere(timeutil, 'now', return_value=stamp)
        self.clock.start()

    def app(self):
        app = object.__new__(machine_main.App)
        app.store = self.store
        app.config = {'accounts': [GMAIL], 'digest_at': '08:30'}
        app.model_usage = app.usage_limit = app.fleet = None
        app.teammate_addresses = lambda: []
        return app

    def prepared(self, draft=DRAFT, title=None):
        """The Machine's draft on the to-do, as a preparation saves it (and the proposal log keeps it)."""
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=?" + (',title=?' if title else '') + ' WHERE id=?',
                       (json.dumps(draft), *((title,) if title else ()), self.sid))
            draft_saved(db, self.sid, draft, timeutil.now())
            proposals.note(db, self.sid, 'preparation')
        return draft

    def send(self, revision, at='2026-10-19T09:05:00+00:00', tap='tap-1'):
        self.at(at)
        self.store.confirm_action(self.sid, revision, tap, 'dashboard')
        self.at('2026-10-19T09:05:30+00:00')  # claimed now, out a little later (the clock moves between them, as a live one does)
        self.app().action_step(self.transport)

    def job(self):
        with self.store.connect() as db:
            return dict(db.execute("SELECT * FROM action_jobs WHERE suggestion_id=? AND status='sent'", (self.sid,)).fetchone())

    def outcomes(self, of_kind='action_job', of_id=None):
        with self.store.connect() as db:
            return action_outcomes.of(db, of_kind, of_id or self.job()['id'])

    def links(self, outcome, kind):
        return [(l['id'], l['version']) for l in outcome['links'] if l['kind'] == kind]


class SentAsWritten(Case):
    def test_a_send_as_written_gives_one_outcome_with_its_proof(self):
        self.prepared()
        self.send(DRAFT['revision'])
        self.assertEqual(len(self.transport.sent), 1)
        job = self.job()
        out = self.outcomes()
        self.assertEqual([(o['kind'], o['class'], o['certainty'], o['judged_by']) for o in out],
                         [('sent_as_written', 'delivery', 'proven', 'rule:hash_and_no_edit')])
        self.assertEqual(self.links(out[0], 'action_job'), [(job['id'], DRAFT['revision'])])
        self.assertEqual(self.links(out[0], 'decision'), [('tap-1', None)])
        self.assertEqual(out[0]['latency'], 60)  # approved 09:05, went 09:06
        with self.store.connect() as db:  # a second settle (a retry, a later pass) writes nothing
            action_outcomes.settled(db, self.sid, job['id'])
        self.assertEqual(len(self.outcomes()), 1)

    def test_edit_approve_and_send_gives_sent_after_edit(self):
        self.prepared()
        self.at('2026-10-19T09:02:00+00:00')
        revised = self.store.revise_draft(self.sid, DRAFT['revision'], 'dashboard', body='Hi Sam, here it is, with the dates.')
        revision = revised['revision'] if isinstance(revised, dict) and 'revision' in revised else None
        with self.store.connect() as db:
            edit = db.execute('SELECT id,new_revision FROM draft_edits WHERE suggestion_id=?', (self.sid,)).fetchone()
        self.send(revision or edit['new_revision'])
        out = self.outcomes()
        self.assertEqual([(o['kind'], o['certainty'], o['judged_by']) for o in out], [('sent_after_edit', 'proven', 'rule:edit_on_chain')])
        self.assertEqual(self.links(out[0], 'draft_edit'), [(edit['id'], None)])

    def test_the_machines_own_edit_is_no_edit_by_a_person(self):
        self.prepared()
        with self.store.connect() as db:  # a Do it run reworded it (source agent): still the Machine's words
            changed = named({**DRAFT, 'body': 'Hi Sam, here it is again.'})
            db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (json.dumps(changed), self.sid))
            db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                       "VALUES('e1',?,?,?,'email',?,?,'agent',?)", (self.sid, DRAFT['revision'], changed['revision'], DRAFT['body'], changed['body'], timeutil.now()))
        self.send(changed['revision'])
        self.assertEqual([o['kind'] for o in self.outcomes()], ['sent_as_written'])

    def test_words_that_differ_from_the_approved_draft_are_unknown_never_as_written(self):
        self.prepared()
        self.send(DRAFT['revision'])
        job = self.job()
        with self.store.connect() as db:
            db.execute('DELETE FROM outcomes')
            db.execute('UPDATE action_jobs SET payload=? WHERE id=?', (json.dumps({**DRAFT, 'body': 'Something else'}), job['id']))
            self.assertEqual(action_outcomes.settled(db, self.sid, job['id']), 'sent')
        self.assertEqual([(o['kind'], o['certainty']) for o in self.outcomes()], [('sent', 'unknown')])

    def test_a_picked_recipient_is_not_an_edit(self):
        draft = named({**{k: v for k, v in DRAFT.items() if k != 'to'}, 'to_options': ['sam@client.example', 'pat@client.example']})
        self.prepared(draft)
        self.at('2026-10-19T09:05:00+00:00')
        self.store.confirm_action(self.sid, draft['revision'], 'tap-1', 'dashboard', recipients=['pat@client.example'])
        self.at('2026-10-19T09:06:00+00:00')
        self.app().action_step(self.transport)
        self.assertEqual([o['kind'] for o in self.outcomes()], ['sent_as_written'])

    def test_no_outcome_row_means_unknown_never_not_replied(self):
        self.prepared()
        self.send(DRAFT['revision'])
        replies = [o for o in self.outcomes() if o['class'] == 'reply']
        self.assertEqual(replies, [])  # nothing says "not replied": the absence is all there is
        with self.store.connect() as db:
            self.assertEqual(action_outcomes.of(db, 'action_job', 'no-such-job'), [])


class Shown(Case):
    def test_approving_revision_3_while_4_exists_links_the_payload_to_3(self):
        with self.store.connect() as db:
            proposals.note(db, self.sid, 'feature')  # revision 1: as first proposed
        self.prepared(named({**DRAFT, 'body': 'An older draft.'}))  # 2
        self.at('2026-10-19T08:30:00+00:00')
        self.prepared()  # 3: the draft the owner reads
        with self.store.connect() as db:
            three = proposals.presented(db, self.sid, DRAFT['revision'])
            talk_live.saw(db, self.sid, DRAFT['revision'], 'digest', timeutil.now(), three)
        self.at('2026-10-19T08:40:00+00:00')
        self.prepared(title='Reply to Sam about the pilot')  # 4: a background update renamed it, same draft
        with self.store.connect() as db:
            newest = db.execute('SELECT max(revision) FROM proposal_revisions WHERE suggestion_id=?', (self.sid,)).fetchone()[0]
        self.assertEqual((three, newest), (3, 4))
        self.send(DRAFT['revision'])
        out = self.outcomes()[0]
        self.assertEqual(self.links(out, 'proposal'), [(self.sid, '3')])  # the one on screen, not the newest
        self.assertEqual(self.links(out, 'proposal_first'), [(self.sid, '3')])

    def test_nothing_shown_leaves_the_revision_unknown(self):
        self.prepared()
        self.send(DRAFT['revision'])
        self.assertEqual(self.links(self.outcomes()[0], 'proposal'), [])


class States(Case):
    def test_every_state_of_a_job_is_kept_in_order(self):
        self.prepared()
        self.send(DRAFT['revision'])
        job = self.job()
        with self.store.connect() as db:
            states = [r['state'] for r in db.execute('SELECT state FROM action_states WHERE job_id=? ORDER BY rowid', (job['id'],))]
            db.execute("UPDATE action_jobs SET updated_at=updated_at WHERE id=?", (job['id'],))  # no change of state: no row
            self.assertEqual(db.execute('SELECT count(*) FROM action_states WHERE job_id=?', (job['id'],)).fetchone()[0], len(states))
        self.assertEqual(states[0], 'queued')
        self.assertEqual(states[-1], 'sent')
        self.assertIn('sending', states)

    def test_flag_off_writes_nothing(self):
        self.store.config = {'outcomes': False}
        self.prepared()
        self.send(DRAFT['revision'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM outcomes').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM action_states').fetchone()[0], 0)


class Replies(Case):
    def sent(self):
        self.prepared()
        self.send(DRAFT['revision'])
        with self.store.connect() as db:
            action_outcomes.replies(db)  # the first pass starts the cursor here
        return self.job()

    def scan(self):
        with self.store.connect() as db:
            return action_outcomes.replies(db, ['owner@example.com'])

    def test_a_reply_in_the_thread_links_the_job_and_the_message(self):
        job = self.sent()
        self.at('2026-10-19T10:00:00+00:00')
        self.store.commit_page('work', {}, [mail('in2', '2026-10-19T09:30:00+00:00')])
        self.assertEqual(self.scan(), 1)
        reply = [o for o in self.outcomes() if o['kind'] == 'replied']
        with self.store.connect() as db:
            event = db.execute("SELECT id,version FROM events WHERE source_id='in2'").fetchone()
        self.assertEqual([(o['certainty'], o['judged_by'], o['latency']) for o in reply], [('likely', 'rule:same_thread', 24 * 60)])
        self.assertEqual(self.links(reply[0], 'event'), [(str(event['id']), str(event['version']))])
        self.assertEqual(self.links(reply[0], 'action_job'), [(job['id'], None)])
        self.assertEqual(self.scan(), 0)  # read once

    def test_in_reply_to_proves_it_and_the_owners_own_message_is_no_reply(self):
        job = self.sent()
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET rfc_message_id='<sent-1@mail.example>' WHERE id=?", (job['id'],))
        self.at('2026-10-19T10:00:00+00:00')
        self.store.commit_page('work', {}, [mail('mine', '2026-10-19T09:20:00+00:00', who='Owner <owner@example.com>'),
                                            mail('in3', '2026-10-19T09:40:00+00:00', thread='other', **{'in-reply-to': '<sent-1@mail.example>'})])
        self.assertEqual(self.scan(), 1)
        reply = [o for o in self.outcomes() if o['kind'] == 'replied']
        self.assertEqual([(o['certainty'], o['judged_by']) for o in reply], [('proven', 'rule:in_reply_to')])

    def test_a_message_before_the_send_is_no_reply(self):
        self.sent()
        self.store.commit_page('work', {}, [mail('early', '2026-10-19T09:00:00+00:00')])
        self.assertEqual(self.scan(), 0)


class Bounced(Case):
    def test_a_delivery_report_links_to_the_job(self):
        self.prepared()
        self.send(DRAFT['revision'])
        job = self.job()
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET rfc_message_id='<sent-1@mail.example>' WHERE id=?", (job['id'],))
        self.at('2026-10-19T09:10:00+00:00')
        self.store.commit_page('work', {}, [mail('dsn', '2026-10-19T09:08:00+00:00', who='Mail Delivery Subsystem <mailer-daemon@googlemail.com>')])
        with self.store.connect() as db:
            event = dict(db.execute("SELECT * FROM events WHERE source_id='dsn'").fetchone())
            bounces.record(db, event, {'recipients': [{'address': 'sam@client.example', 'kind': 'hard', 'status': '5.1.1'}],
                                       'original_id': '<sent-1@mail.example>'})
            bounces.record(db, event, {'recipients': [{'address': 'sam@client.example', 'kind': 'hard', 'status': '5.1.1'}],
                                       'original_id': '<sent-1@mail.example>'})  # the same report again: nothing new
        out = [o for o in self.outcomes() if o['kind'] == 'bounced']
        self.assertEqual([(o['class'], o['certainty'], o['judged_by']) for o in out], [('delivery', 'proven', 'rule:delivery_report_hard')])
        self.assertEqual(self.links(out[0], 'event'), [(str(event['id']), str(event['version']))])


class Closes(Case):
    def test_a_handled_close_keeps_the_messages_that_showed_it(self):
        self.store.commit_page('work', {}, [mail('done', '2026-10-19T07:55:00+00:00')])
        with self.store.connect() as db:
            done = db.execute("SELECT id FROM events WHERE source_id='done'").fetchone()[0]
        self.assertTrue(self.store.close_handled(self.sid, 'Sam already has it', [done]))
        out = self.outcomes('todo', self.sid)
        self.assertEqual([(o['kind'], o['class'], o['certainty'], o['judged_by']) for o in out], [('done', 'completion', 'likely', 'model:handled_check')])
        self.assertEqual([l['kind'] for l in out[0]['links']], ['decision', 'event'])
        self.assertTrue(out[0]['links'][0]['id'].startswith('handled:'))

    def test_a_kept_promise_names_the_message_that_showed_it(self):
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='in1'").fetchone()[0]
            pid = db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) "
                             "VALUES('theirs','Sam','send the dates',?,?,'work','open',?,?)", (T0, event, T0, T0)).lastrowid
            from machine.store.promises import promise_logged
            promise_logged(db, pid, 'kept', f'check:{event}')
            promise_logged(db, pid, 'kept', f'check:{event}')  # logged twice: one outcome
            out = action_outcomes.of(db, 'promise', pid)
        self.assertEqual([(o['kind'], o['certainty'], o['judged_by']) for o in out], [('promise_kept', 'likely', 'model:promise_check')])
        self.assertEqual([l['kind'] for l in out[0]['links']], ['promise', 'event'])


class Deletion(Case):
    def test_a_message_that_goes_takes_its_links_and_the_note(self):
        self.store.commit_page('work', {}, [mail('done', '2026-10-19T07:55:00+00:00')])
        with self.store.connect() as db:
            done = db.execute("SELECT id FROM events WHERE source_id='done'").fetchone()[0]
        self.store.close_handled(self.sid, 'Sam already has it', [done])
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'work', ['done'], reason='owner_exclude_rule')
        out = self.outcomes('todo', self.sid)
        self.assertEqual([l['kind'] for l in out[0]['links']], ['decision'])
        self.assertIsNone(out[0]['note'])

    def test_a_to_do_that_goes_takes_its_outcomes_states_and_links(self):
        self.prepared()
        self.send(DRAFT['revision'])
        with self.store.connect() as db:
            for table in ('outcomes', 'action_states'):
                db.execute(f'DELETE FROM {table} WHERE suggestion_id=?', (self.sid,))  # as work_removal.purge deletes by suggestion_id
            self.assertEqual(db.execute('SELECT count(*) FROM outcome_links').fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
