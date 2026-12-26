"""What an action did in the world (machine/store/action_effects.py): a sent job keeps its receipt and an effect key
made from where it landed and what it answered, never from its words. A second draft for the same effect is recognized:
earlier() finds the first one before sending, and the send records it, report-only. It never blocks a send. No live
sends: a fake outbox."""
import contextlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machine import timeutil
from test_action_outcomes import Case, DRAFT, named
import machine.main as machine_main
from machine.store import action_effects
from machine.bot import run as bot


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

    def replies(self, **fields):
        first = self.prepared(named({**DRAFT, 'in_reply_to': '<in1@mail.example>', **fields}))
        self.send(first['revision'])
        prior = self.sid
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='in1'").fetchone()[0]
        self.sid = self.store.suggest('another-reply', 'Reply again', 'Confirm the plan', [event])['id']
        return prior, self.prepared(named({**first, 'body': 'Confirming Friday works.'}))

    def test_only_warn_after_reconciliation_finds_the_send(self):
        with patch.object(self.transport, 'send', return_value={}) as send:
            prior, reply = self.replies()
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT status FROM action_jobs').fetchone()[0], 'uncertain')
                self.assertFalse(action_effects.reply_note(db, self.sid, reply))
            self.transport.in_sent_mail.add(prior)
            self.at('2026-10-19T10:00:00+00:00')
            self.app().action_step(self.transport)
            send.assert_called_once()
            with self.store.connect() as db:
                self.assertEqual(action_effects.reply_note(db, self.sid, reply)['earlier_reply']['id'], prior)

    def test_reply_fixtures(self):
        prior, reply = self.replies(to=['sam@client.example', 'team@client.example'], cc=['ops@client.example'])
        matches = [{}, {'subject': 'Friday'}, {'to': ['TEAM@client.example', 'sam@client.example']},
                   {'cc': ['OPS@client.example']}, {'body': 'One more thing: please use the side entrance.'}]
        others = [{'in_reply_to': ref} for ref in ('<in2@mail.example>', '<IN1@mail.example>', '', None, 'T')]
        others += [{'account_id': 'home'}, {'account_id': ''}, {'to': []}, {'to': ['sam@client.example']},
                   {'to_options': reply['to']}, {'cc': []}, {'bcc': ['archive@client.example']},
                   {'cc': ['sales@client.example']}, {'kind': 'slack'}, {'kind': 'calendar'}]
        with self.store.connect() as db:
            for fields in matches + others:
                with self.subTest(fields=fields):
                    view = action_effects.reply_note(db, self.sid, named({**reply, **fields}))
                    self.assertEqual(view.get('earlier_reply', {}).get('id'), prior if fields in matches else None)

    def test_approval_views_and_recovery(self):
        prior, reply = self.replies()
        app = self.app()
        app.ai_issuer = lambda: 'https://machine.example'
        def dashboard():
            with self.store.connect() as db:
                row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())
                return self.store.suggestion_result(row, db)['next_actions'][0]
        with patch.object(action_effects, 'earlier', side_effect=RuntimeError('unavailable')):
            self.assertNotIn('earlier_reply', dashboard())
        note = dashboard()['earlier_reply']
        self.assertEqual(note['id'], prior)
        self.assertIn('19', note['warning'])
        self.assertEqual(dashboard()['revision'], reply['revision'])
        siri = app.siri_draft({'id': self.sid})
        self.assertIn(note['warning'], siri['say'])
        self.assertEqual(siri['text'], reply['body'])
        with patch.object(app, 'card_chat_service', return_value=([], {})):
            public, shown = bot.result_text(app, self.sid, 'job', {'body': 'Ready'})
            private, again = bot.result_text(app, self.sid, 'job', {'body': 'Ready'}, private=True)
            self.assertNotIn(note['warning'], public)
            self.assertIn(note['warning'], private)
            self.assertEqual(shown, again)
            self.assertTrue(again)
            room = bot.jobs.TEXT_MAX - len(public) - 3  # the public text has the link: this fits whole, but not with the note
            full, kept = bot.result_text(app, self.sid, 'job', {'body': 'Ready' + 'x' * room}, private=True)
            self.assertNotIn(note['warning'], full)
            self.assertEqual(kept, shown)
        def read():
            return app.ai_tool_get_todo({'area': 'work', 'id': 'reader'}, {'id': self.sid})[0]['draft']
        self.assertEqual(read()['earlier_reply'], {'warning': note['warning'], 'link': app.ai_link(prior)})
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET area='personal' WHERE id=?", (prior,))
        self.assertNotIn('earlier_reply', read())
        self.send(reply['revision'], at='2026-10-19T09:10:00+00:00', tap='tap-2')
        self.assertEqual(len(self.transport.sent), 2)
        self.assertNotIn('earlier_reply', dashboard())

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
