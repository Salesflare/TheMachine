"""A signal review's status is light and read once (machine/app/review_status.py): every open to-do in short, every done one
as a line, under the cut of a review's replies; a second status in the same review only what changed; the open to-dos on
the batch's own threads, chats and senders whole in the claim's reply. Chats, the CLI and a to-do's run keep the status
they had. Made-up data only, on a store as a Machine keeps it."""
import json
import os
import sqlite3
from pathlib import Path
import tempfile
import unittest
import unittest.mock
import uuid

import machine.app.status as machine_app_status
import machine.main as machine_main
import machine.text as machine_text
from machine import todo_states
from machine.app import batch_review, review_status

SESSION = 'agent:main:assistant-review-signals-' + 'a' * 32
CUT = 64000  # OpenClaw's tool-result cut
BODY = 'Robin waits for the revised quote with the oak option and the lower patio before their board meets next week. ' * 7  # ~700


def message(n, kind='gmail.message', **meta):
    return {'account_id': 'work', 'source_id': f'm{n}', 'kind': kind, 'title': f'Message {n}', 'occurred_at': '2026-11-20T10:00:00+00:00',
            'body': f'Message number {n}', 'metadata': meta, 'deleted': False}


class Store(unittest.TestCase):
    def setUp(self):
        patcher = unittest.mock.patch.dict(os.environ)  # sealed here whatever the run chose (as test_message_seal.py)
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop('MESSAGE_PROTECTION_TEST', None)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite', protect=True)  # sealed, as every Machine is by default
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, {'accounts': []}

    def events(self, *rows):
        self.store.commit_page('work', {}, list(rows))
        with self.store.connect() as db:
            return {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}

    def card(self, n, evidence, status='pending', title=None):
        sid = self.store.suggest(f'matter:{n}', (title or f'Send the revised quote, matter {n}')[:89], BODY[:699], [evidence])['id']
        if status != 'pending':
            with self.store.connect() as db:
                db.execute('UPDATE suggestions SET status=? WHERE id=?', (status, sid))
                db.execute('INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,?,?,?)',
                           (uuid.uuid4().hex, sid, 'complete', '', 'dashboard', '2026-11-21T10:00:00+00:00'))
        return sid

    def status(self, **args):
        return self.app.action('status', args)


class LightStatus(Store):
    def setUp(self):
        super().setUp()
        ids = self.events(message(1))
        self.open = [self.card(n, ids['m1'], title='x' * 89) for n in range(150)]
        self.done = [self.card(1000 + n, ids['m1'], 'completed') for n in range(100)]

    def test_a_review_gets_every_open_to_do_in_short_under_the_cut(self):
        light = self.status(_review_session=SESSION)
        self.assertEqual({c['id'] for c in light['suggestions']}, set(self.open))  # every open one, by id and title
        self.assertTrue(all('body' not in c and len(c.get('body_start', '')) <= review_status.BODY_START + 1 for c in light['suggestions']))
        self.assertTrue(all(isinstance(d, str) for d in light['done']))
        self.assertLessEqual(len(machine_text.encoded(light)), review_status.REVIEW_PAGE_CHARS)
        self.assertLess(len(machine_text.encoded(light)) * 1.3, CUT)  # read escaped once more inside the tool's reply
        if len(light['done']) < len(self.done):
            self.assertIn('left_out', light)  # what went is said

    def test_the_status_today_ran_past_the_cut_on_this_list(self):
        # why: with 150 open to-dos compact_status's 400 characters each no longer fit, and the end was cut unread
        today = self.status()
        self.assertGreater(len(machine_text.encoded(today)), CUT)

    def test_fit_keeps_every_open_to_do_and_says_what_went(self):
        compact = machine_app_status.compact_status(self.store.snapshot([], lean=True))
        tight = review_status.fit(review_status.light(compact), limit=20000)
        self.assertEqual({c['id'] for c in tight['suggestions']}, set(self.open))
        self.assertEqual(tight['done'], [])
        self.assertIn('body_start of', tight['left_out'])


class ReadOnce(Store):
    def setUp(self):
        super().setUp()
        ids = self.events(message(1))
        self.evidence = ids['m1']
        self.first = self.card(1, ids['m1'])
        self.card(2, ids['m1'], 'completed')

    def test_the_log_counts_what_went_to_fit(self):
        whole = {'suggestions': [{'id': f'o{n}', 'title': 'Call Kim', 'body_start': 'x' * 100} for n in range(3)], 'done': [f'd{n} Pay 40 euros (2026-11-08)' for n in range(12)]}
        size = len(machine_text.encoded(whole))
        self.assertEqual(review_status.left(whole), {'done_dropped': 0, 'open_shortened': 0})
        some = review_status.fit(json.loads(json.dumps(whole)), limit=size - 1)
        self.assertEqual(review_status.left(some), {'done_dropped': 12 - len(some['done']), 'open_shortened': 0})
        self.assertIn(len(some['done']), range(1, 12))
        tight = review_status.fit(json.loads(json.dumps(whole)), limit=400)
        self.assertEqual(review_status.left(tight), {'done_dropped': 12, 'open_shortened': sum('body_start' not in c for c in tight['suggestions'])})
        self.assertGreater(review_status.left(tight)['open_shortened'], 0)
        said = batch_review.part_sizes([], tight, {}, {'handled_next': True, 'plans': ()})
        self.assertRegex(said, r'messages=2 done_dropped=12 open_shortened=[1-3]$')

    def test_a_second_status_in_the_same_review_gives_only_what_changed(self):
        whole = self.status(_review_session=SESSION)
        self.assertEqual(len(whole['suggestions']), 1)
        again = self.status(_review_session=SESSION)
        self.assertEqual((again['suggestions'], again['done']), ([], []))
        self.assertIn('2 to-dos', again['already_read'])
        new = self.card(3, self.evidence)  # the review saved one
        self.assertEqual([c['id'] for c in self.status(_review_session=SESSION)['suggestions']], [new])
        later = self.events(message(2))['m2']
        self.store.suggest('matter:1', 'Send the revised quote, now with the lower patio', BODY[:699], [later], card_id=self.first, match=True)
        self.assertEqual([c['id'] for c in self.status(_review_session=SESSION)['suggestions']], [self.first])  # changed: shown again

    def test_again_reads_it_whole_and_another_review_reads_it_whole(self):
        self.status(_review_session=SESSION)
        self.assertEqual(len(self.status(_review_session=SESSION, again=True)['suggestions']), 1)
        self.assertEqual(len(self.status(_review_session=SESSION[:-1] + 'b')['suggestions']), 1)

    def test_chats_the_cli_and_a_to_dos_run_keep_todays_status(self):
        for args in ({}, {'_review_session': 'agent:main:assistant-review-preparation-' + 'a' * 32}, {'_review_session': 'agent:main:main'}):
            for _ in range(2):  # and read as often as asked
                got = self.status(**args)
                self.assertIn('body', got['suggestions'][0], args)
                self.assertNotIn('already_read', got)
        self.assertEqual(self.status(_review_session=SESSION, suggestion_id=self.first)['suggestion']['id'], self.first)  # one in full

    def test_the_plugin_passes_the_session_of_a_signal_review_only(self):
        plugin = (Path(__file__).resolve().parent.parent / 'openclaw-plugin' / 'index.ts').read_text()
        self.assertIn("if (params.action === 'status' && /^agent:main:assistant-review-signals-/.test(key)) args._review_session = key;", plugin)
        self.assertTrue(SESSION.startswith('agent:main:assistant-review-signals-'))


class OpenHere(Store):
    def test_the_open_to_dos_on_the_batchs_threads_chats_and_senders_come_whole(self):
        news = {'from': 'Deals <news@shop.example>', 'list_unsubscribe': '<mailto:out@shop.example>'}
        ids = self.events(message(1, thread_id='t1', **{'from': 'Robin <robin@acme.example>'}),
                          message(2, 'whatsapp.message', chat_id='c1@g.us'),
                          message(3, 'slack.message', channel_id='C1', conversation_type='channel'),
                          message(4, thread_id='t9', **{'from': 'Kim <kim@other.example>'}),
                          message(5, thread_id='t2', **{'from': 'Robin <robin@acme.example>'}),
                          message(6, 'whatsapp.message', chat_id='c1@g.us'),
                          message(7, 'slack.message', channel_id='C1', conversation_type='channel'),
                          message(8, thread_id='t1', **{'from': 'Sam <sam@acme.example>'}),
                          message(10, 'slack.message', channel_id='D1', conversation_type='im'),
                          message(11, thread_id='t3', **news),
                          message(12, 'slack.message', channel_id='D1', conversation_type='im'),
                          message(13, thread_id='t4', **news))
        raw = sqlite3.connect(Path(self.temp.name) / 'events.sqlite')
        self.addCleanup(raw.close)
        at_rest = ' '.join(r[0] for r in raw.execute('SELECT metadata FROM events'))
        self.assertNotIn('list_unsubscribe', at_rest)  # sealed at rest, as on a Machine: only the store's connection opens it
        self.assertNotIn('conversation_type', at_rest)
        mail, chat, channel, other, dm, letter = (self.card(n, ids[f'm{n}']) for n in (1, 2, 3, 4, 10, 11))
        self.card(9, ids['m1'], 'completed')  # done: not here
        batch = [ids[f'm{n}'] for n in (5, 6, 7, 8, 12, 13)]
        with self.store.connect() as db:
            found = review_status.here(db, batch, todo_states.OPEN)
        by = {c['id']: c for c in found}
        self.assertEqual(set(by), {mail, chat, dm})  # same sender and thread; same chat; same Slack DM
        self.assertEqual(by[mail]['shares_with_signals'], sorted([ids['m5'], ids['m8']]))
        self.assertLessEqual(len(by[chat]['body']), 401)  # its first 400 characters
        for wide in (other, channel, letter):  # another sender; a Slack channel; a newsletter's sender
            self.assertNotIn(wide, by)
        for kind, text in raw.execute('SELECT kind,metadata FROM events WHERE source_id IN (?,?,?,?)', ('m5', 'm7', 'm12', 'm13')):
            resting = json.loads(text)
            keys = review_status.keys_of(kind, resting)  # metadata as it rests, unopened
            # unopened, a mail with sealed keys can't be told from a newsletter: its sender is left out, never guessed
            self.assertEqual(bool([k for k in keys if k[0] == 'sender']), kind == 'gmail.message' and 'mc1_sealed' not in resting)
            # by the plain channel_id (not by 'D1' anywhere in the text: the sealed part's base64 has it now and then)
            self.assertEqual(bool([k for k in keys if k[0] == 'chat']), kind == 'slack.message' and resting.get('channel_id') == 'D1', text)

    def test_the_claim_carries_them_and_only_while_it_fits(self):
        ids = self.events(message(1, 'whatsapp.message', chat_id='c1@g.us'))
        mine = self.card(1, ids['m1'])
        self.events(message(2, 'whatsapp.message', chat_id='c1@g.us'))
        self.app.config = {'accounts': [{'id': 'work'}]}
        self.app.fleet = None
        claim = self.app.events_action('begin_analysis', {'account_ids': ['work'], 'limit': 120})
        self.assertEqual([c['id'] for c in claim['open_todos_here']], [mine])
        self.assertLessEqual(len(machine_text.encoded(claim)), CUT - 2000)

    def test_at_most_ten_and_within_their_room(self):
        ids = self.events(message(1, 'whatsapp.message', chat_id='c1@g.us'), message(2, 'whatsapp.message', chat_id='c1@g.us'))
        for n in range(30):
            self.card(n, ids['m1'])
        with self.store.connect() as db:
            found = review_status.here(db, [ids['m2']], todo_states.OPEN)
        self.assertLessEqual(len(found), review_status.HERE_MAX)
        self.assertLessEqual(len(json.dumps(found, ensure_ascii=False)), review_status.HERE_CHARS)
        with self.store.connect() as db:
            self.assertEqual(review_status.here(db, [], todo_states.OPEN), [])


if __name__ == '__main__':
    unittest.main()


class ForBatch(Store):
    def setUp(self):
        super().setUp()
        self.ids = self.events(message(1, thread_id='t1', **{'from': 'Robin Vale <robin@acme.example>'}),
                               message(2, thread_id='t2', **{'from': 'Karin Lund <karin@other.example>'}),
                               message(3, thread_id='t3', **{'from': 'Ines Roth <ines@third.example>'}))
        self.robin, self.kim, self.ines = (self.card(n, self.ids[f'm{n}']) for n in (1, 2, 3))
        self.done = self.card(4, self.ids['m1'], 'completed')
        chat = {**message(5, 'whatsapp.message', chat_id='c5@s.whatsapp.net', sender_display='Robin Vale', chat_name='Robin Vale'), 'body': 'All good, Karin got it yesterday'}
        self.new = self.events(chat)['m5']

    def read(self, **flags):
        self.app.config = {'accounts': [], **flags}
        return review_status.for_batch(self.app, SESSION, {'analysis_id': 'a1'}, [self.new])

    def test_off_it_is_the_status_of_any_review(self):
        status, claim = self.read()
        self.assertEqual(claim, {'analysis_id': 'a1'})
        self.assertIn('review_health', status)
        self.assertTrue(all(c['dedupe_key'] for c in status['suggestions']))

    def test_lean_leaves_out_what_no_answer_uses(self):
        status, claim = self.read(review_status_lean=True)
        self.assertEqual(set(status), {'suggestions', 'done', 'decisions', 'note'})
        self.assertEqual({c['id'] for c in status['suggestions']}, {self.robin, self.kim, self.ines})
        self.assertTrue(all(set(c) == {'id', 'title', 'body_start'} for c in status['suggestions']))
        self.assertTrue(status['done'][0].startswith(self.done))
        self.assertEqual(claim, {'analysis_id': 'a1'})

    def test_a_state_that_matters_stays(self):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='snoozed',snoozed_until='2027-01-04T08:00:00+00:00' WHERE id=?", (self.kim,))
        lean, lines = self.read(review_status_lean=True)[0], self.read(review_status_lines=True)[0]
        self.assertEqual(next(c for c in lean['suggestions'] if c['id'] == self.kim)['status'], 'snoozed')
        self.assertIn('"status":"snoozed"', next(c for c in lines['suggestions'] if c.startswith(self.kim)))

    def test_lines_list_every_open_to_do_and_the_near_ones_with_their_text(self):
        status, claim = self.read(review_status_lines=True)
        self.assertEqual({c.split(' ', 1)[0] for c in status['suggestions']}, {self.robin, self.kim, self.ines})
        near = {c['id']: c for c in claim['open_todos_here']}
        self.assertEqual(set(near), {self.robin, self.kim})  # the sender, by mail before; the one the text names
        self.assertEqual(near[self.robin]['shares_with_signals'], [self.new])
        self.assertIn('Robin waits for the revised quote', near[self.robin]['body'])

    def test_one_already_whole_comes_once_and_a_first_name_on_many_to_dos_says_nothing(self):
        with self.store.connect() as db:
            self.assertEqual([c['id'] for c in review_status.near(db, [self.new], todo_states.OPEN, {self.robin})], [self.kim])
        for n in range(3):
            self.card(10 + n, self.ids['m2'])
        with self.store.connect() as db:
            self.assertEqual([c['id'] for c in review_status.near(db, [self.new], todo_states.OPEN)], [self.robin])

    def test_a_long_list_keeps_its_done_ones(self):
        for n in range(200):
            self.card(100 + n, self.ids['m3'], title=f'{n} ' + 'x' * 80)
        now, lines = self.read()[0], self.read(review_status_lines=True)[0]
        self.assertGreater(review_status.left(now)['done_dropped'], 0)
        self.assertEqual(review_status.left(lines)['done_dropped'], 0)
        self.assertEqual(len(lines['suggestions']), 203)
        self.assertLess(len(machine_text.encoded(lines)), len(machine_text.encoded(now)))
