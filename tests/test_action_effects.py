"""What an action did in the world (machine/store/action_effects.py): a sent job keeps its receipt and an effect key
made from where it landed and what it answered, never from its words. A second draft for the same effect is recognized:
earlier() finds the first one before sending, and the send records it, report-only. It never blocks a send. No live
sends: a fake outbox."""
import contextlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import timeutil
from test_action_outcomes import Case, DRAFT, named
import machine.main as machine_main
from machine.store import action_effects


def effects(store):
    with store.connect() as db:
        return [dict(r) for r in db.execute('SELECT * FROM action_effects ORDER BY rowid')]


class Receipt(Case):
    def test_a_send_keeps_its_receipt_and_key(self):
        self.prepared()
        self.send(DRAFT['revision'])
        job = self.job()
        [row] = effects(self.store)
        self.assertEqual((row['job_id'], row['suggestion_id'], row['kind']), (job['id'], self.sid, 'email'))
        self.assertEqual(row['provider_id'], 'm-' + job['id'])
        self.assertEqual((row['anchor_kind'], row['anchor_id'], row['earlier_id'], row['url']), ('subject', None, None, None))
        self.assertEqual(row['effect_key'], action_effects.key(DRAFT)[0])
        self.assertEqual(len(row['effect_key']), 32)
        with self.store.connect() as db:  # once per job
            self.assertIsNone(action_effects.executed(db, job['id'], {'message_id': 'other'}))
        self.assertEqual(len(effects(self.store)), 1)

    def test_a_second_draft_for_the_same_effect_is_recognized_and_still_sent(self):
        self.prepared()
        with self.store.connect() as db:
            self.assertIsNone(action_effects.earlier(db, self.sid, DRAFT))  # nothing went yet
        self.send(DRAFT['revision'])
        first = self.job()['id']
        with self.store.connect() as db:
            self.assertIsNone(action_effects.earlier(db, self.sid, DRAFT))  # its own send is no earlier one
            event = db.execute("SELECT id FROM events WHERE source_id='in1'").fetchone()[0]
        self.sid = self.store.suggest('reply-sam-again', 'Reply to Sam again', 'Answer about the pilot', [event])['id']
        other = named({**DRAFT, 'body': 'Hello Sam, as promised.', 'subject': 'RE:  pilot'})  # other words, same effect
        self.prepared(other)
        with self.store.connect() as db:
            self.assertEqual(action_effects.earlier(db, self.sid, other)['job_id'], first)
        self.send(other['revision'], at='2026-10-19T09:10:00+00:00', tap='tap-2')
        self.assertEqual(len(self.transport.sent), 2)  # informs only: the approved send went
        rows = effects(self.store)
        self.assertEqual([r['earlier_id'] for r in rows], [None, first])
        self.assertEqual(rows[0]['effect_key'], rows[1]['effect_key'])

    def test_off_writes_nothing(self):
        self.store.config = {'outcomes': False}
        self.prepared()
        self.send(DRAFT['revision'])
        self.assertEqual(len(self.transport.sent), 1)
        self.assertEqual(effects(self.store), [])

    def test_a_record_that_fails_leaves_the_send_sent(self):
        self.prepared()
        with patch.object(action_effects, 'key', side_effect=RuntimeError('boom')):
            self.send(DRAFT['revision'])
        self.assertEqual(self.job()['status'], 'sent')
        self.assertEqual(effects(self.store), [])


class Key(unittest.TestCase):
    def test_where_it_lands_and_what_it_answers_make_the_key_not_the_words(self):
        mail = {'kind': 'email', 'account_id': 'work', 'to': ['Sam@Client.example', 'kim@client.example'], 'subject': 'Pilot', 'body': 'A'}
        key = action_effects.key(mail)
        self.assertEqual(key[1:], ('subject', None))
        self.assertEqual(action_effects.key({**mail, 'body': 'B', 'revision': 'r2'})[0], key[0])
        self.assertEqual(action_effects.key({**mail, 'to': ['kim@client.example', 'sam@client.example']})[0], key[0])
        self.assertEqual(action_effects.key({**mail, 'subject': 'Fwd: RE: pilot'})[0], key[0])
        self.assertNotEqual(action_effects.key({**mail, 'to': ['sam@client.example']})[0], key[0])
        self.assertNotEqual(action_effects.key({**mail, 'account_id': 'home'})[0], key[0])
        replied = action_effects.key({**mail, 'in_reply_to': '<a@mail.example>'})
        self.assertEqual(replied[1:], ('in_reply_to', '<a@mail.example>'))
        self.assertNotEqual(replied[0], action_effects.key({**mail, 'in_reply_to': '<b@mail.example>'})[0])

    def test_a_chat_message_is_anchored_to_the_newest_message_of_its_to_do(self):
        chat = {'kind': 'telegram', 'chat_id': '42', 'text': 'On my way'}
        self.assertEqual(action_effects.key(chat), (None, None, None))  # nothing to recognize it by
        anchored = action_effects.key(chat, 7)
        self.assertEqual(anchored[1:], ('event', '7'))
        self.assertEqual(action_effects.key({**chat, 'text': 'Coming'}, 7)[0], anchored[0])
        self.assertNotEqual(action_effects.key(chat, 8)[0], anchored[0])

    def test_a_change_is_its_whole_content_and_some_actions_have_no_key(self):
        change = {'kind': 'calendar', 'operation': 'move', 'event_id': 'e1', 'start': '2026-10-20T10:00:00+00:00', 'label': 'Move it'}
        self.assertEqual(action_effects.key({**change, 'label': 'Move the call'})[0], action_effects.key(change)[0])
        self.assertNotEqual(action_effects.key({**change, 'start': '2026-10-20T11:00:00+00:00'})[0], action_effects.key(change)[0])
        for kind in ('merge', 'finish', None):
            self.assertEqual(action_effects.key({'kind': kind, 'pr': 1}), (None, None, None))
        self.assertEqual(action_effects.key('not a dict'), (None, None, None))

    def test_a_message_that_goes_clears_the_anchor_that_names_it(self):
        with tempfile_store() as store:
            with store.connect() as db:
                db.execute("INSERT INTO action_effects(job_id,suggestion_id,at,kind,effect_key,anchor_kind,anchor_id) VALUES('j','s',?,'telegram','k','event','7')",
                           (timeutil.now(),))
                self.assertEqual(action_effects.forget_events(db, [7, 'x']), 1)
                self.assertIsNone(db.execute("SELECT anchor_id FROM action_effects WHERE job_id='j'").fetchone()[0])
                self.assertEqual(db.execute("SELECT effect_key FROM action_effects WHERE job_id='j'").fetchone()[0], 'k')


@contextlib.contextmanager
def tempfile_store():
    with tempfile.TemporaryDirectory() as tmp:
        yield machine_main.Store(Path(tmp) / 'events.sqlite')


if __name__ == '__main__':
    unittest.main()
