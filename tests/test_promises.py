"""Promises tracker: reviews record promises both ways, someone else's stays open when they write again
until a review or check reads it kept, and an open one becomes a card when it's due. No live calls."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo
import cli
import test_ux as ux
import timeutil
from seams import patch_everywhere  # noqa: E402
import datetime as dt
import machine.actions as machine_actions
import machine.app.preparation as machine_app_preparation
import machine.app.promise_checks as machine_app_promise_checks
import machine.app.recap as machine_app_recap
import machine.cards as machine_cards
import machine.main as machine_main
import machine.prompts.review as machine_prompts_review
import machine.sources.slack as machine_sources_slack

GMAIL = {'id': 'work', 'email': 'owner@example.com', 'service': 'gmail', 'transport': 'gog', 'boundary': 'work:Example'}
SLACK = {'id': 'slack', 'service': 'slack', 'transport': 'maton', 'boundary': 'work:Example', 'user_id': 'UOWNER1'}
MONDAY = '2026-10-19T09:00:00+00:00'  # 11:00 in Brussels


def email(source_id, at, sent=False, sender='sam@client.example', thread='t1', title='Contract'):
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at, 'title': title,
            'body': 'I’ll send the signed contract by Friday.', 'deleted': False,
            'metadata': {'from': 'owner@example.com' if sent else sender, 'to': sender if sent else 'owner@example.com',
                         'thread_id': thread, 'labels': ['SENT'] if sent else ['INBOX']}}


class Promises(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        zone = patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('Europe/Brussels'))
        zone.start()
        self.addCleanup(zone.stop)
        self.clock = patch_everywhere(timeutil, 'now', return_value=MONDAY)
        self.clock.start()
        self.addCleanup(lambda: self.clock.stop())  # at() swaps the patcher: stop whichever one runs last, or now() stays faked for later tests
        self.store = machine_main.Store(Path(self.tmp.name) / 'events.sqlite')
        self.store.owner_user_ids = {'UOWNER1'}
        self.store.commit_page('work', {}, [email('theirs', '2026-10-19T08:00:00+00:00'),
                                            email('mine', '2026-10-19T08:30:00+00:00', sent=True, title='Re: Deck')])
        with self.store.connect() as db:
            self.theirs, self.mine = [r[0] for r in db.execute('SELECT id FROM events ORDER BY source_id DESC')]

    def at(self, stamp):
        self.clock.stop()
        self.clock = patch_everywhere(timeutil, 'now', return_value=stamp)
        self.clock.start()

    def app(self):
        app = object.__new__(machine_main.App)
        app.store = self.store
        app.config = {'accounts': [GMAIL, SLACK], 'digest_at': '08:30', 'review_worker': {'enabled': True}}
        app.promise_check_model = lambda config, text: '[]'  # the check before a card (test_handled_first): nothing kept
        return app

    def record(self, **args):
        return self.app().action('promise', {'direction': 'theirs', 'event_id': self.theirs, 'who': 'Sam Lee',
                                             'what': 'send the signed contract', **args})

    def row(self, promise_id):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM promises WHERE id=?', (promise_id,)).fetchone())

    def test_a_promise_is_recorded_once_without_a_card(self):
        saved = self.record(due='2026-10-23')
        self.assertEqual(saved['status'], 'open')
        self.assertTrue(self.record(due='2026-10-23')['duplicate'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM promises').fetchone()[0], 1)

    def test_a_plan_made_together_is_one_promise(self):
        # "Let's go over the deck Sunday" from them, and the yes to it from the owner: the same plan once
        saved = self.record(what='go over the deck together on Sunday', due='2026-10-25')
        again = self.record(direction='mine', event_id=self.mine, who='sam lee', what='Go over the deck  together on Sunday', due='2026-10-25')
        self.assertEqual((again['id'], again['duplicate']), (saved['id'], True))
        # Both sides said it: one plan, kept as the owner's, checked as theirs
        self.assertEqual({k: self.row(saved['id'])[k] for k in ('direction', 'together')}, {'direction': 'mine', 'together': 1})
        self.assertIn('you with Sam Lee: go over the deck', self.store.promises_text())
        # Something else with them, or the same words with someone else, is its own promise
        self.assertEqual(self.record(direction='mine', event_id=self.mine, what='send the deck')['status'], 'open')
        self.assertEqual(self.record(who='Alex Kim', what='go over the deck together on Sunday')['status'], 'open')
        # Once the first is closed, a new one can be recorded
        self.app().action('promise', {'id': saved['id'], 'status': 'kept', 'reason': 'They went over it'})
        self.assertNotIn('duplicate', self.record(event_id=self.mine, what='go over the deck together on Sunday'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM promises').fetchone()[0], 4)

    def test_the_same_promise_stored_twice_is_kept_once(self):
        # Rows from before promise() caught these: both sides of one plan, and one said twice
        with self.store.connect() as db:
            for direction, event, who, what in [('theirs', self.theirs, 'Sam Lee', 'plan the move on Sunday'), ('mine', self.mine, 'sam lee', 'Plan the move  on Sunday'),
                                                ('theirs', self.theirs, 'Alex Kim', 'send the photos'), ('theirs', self.mine, 'Alex Kim', 'send the photos'),
                                                ('mine', self.mine, 'Sam Lee', 'send the deck')]:
                db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?,'open',?,?)",
                           (direction, who, what, '2026-10-25', MONDAY, event, 'work', MONDAY, MONDAY))
        with self.store.connect() as db:
            self.store.settle_promises(db)
        rows = [r for r in self.store.promises() if r['state'] == 'open']
        self.assertEqual(sorted((r['who'], r['direction'], r['together']) for r in rows),
                         [('Alex Kim', 'theirs', 0), ('Sam Lee', 'mine', 0), ('sam lee', 'mine', 1)])
        self.assertEqual([(self.row(i)['status'], self.row(i)['note']) for i in (1, 4)],
                         [('dropped', 'The same as promise 2'), ('dropped', 'The same as promise 3')])

    def test_a_promise_has_its_own_page_with_its_history(self):
        saved = self.record(due='2026-10-23')
        page = self.store.promise_page(saved['id'])
        self.assertEqual({k: page[k] for k in ('who', 'what', 'due', 'state', 'direction')},
                         {'who': 'Sam Lee', 'what': 'send the signed contract', 'due': '2026-10-23', 'state': 'open', 'direction': 'theirs'})
        self.assertEqual([h['kind'] for h in page['history']], ['said', 'noted'])
        self.assertEqual(page['history'][0]['detail'], 'gmail.message')
        self.assertIsNone(page['card'])
        self.assertNotIn('watch', page)
        # The owner moves its date and marks it done on the dashboard: both show in its history, as kinds and dates only
        app = self.app()
        app.action('promise_due', {'id': saved['id'], 'due': '2026-10-30'}, owner_dashboard=True)
        app.action('promise_close', {'id': saved['id'], 'status': 'kept'}, owner_dashboard=True)
        page = self.store.promise_page(saved['id'])
        self.assertEqual((page['due'], page['state']), ('2026-10-30', 'kept'))
        self.assertEqual([(h['kind'], h.get('detail')) for h in page['history']][2:], [('due', '2026-10-30'), ('kept', 'dashboard')])
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            app.action('promise_due', {'id': saved['id'], 'due': '2026-11-02'})
        with self.assertRaisesRegex(ValueError, 'Unknown promise'):
            self.store.promise_page(999)

    def test_direction_must_match_who_wrote_the_message(self):
        with self.assertRaisesRegex(ValueError, 'messages they sent'):
            self.record(direction='mine')
        # Someone else's promise can sit in the owner's own ask that they took on.
        self.assertEqual(self.record(event_id=self.mine, what='make an issue for it')['status'], 'open')
        with self.assertRaisesRegex(ValueError, 'direction'):
            self.record(direction='ours')
        with self.assertRaisesRegex(ValueError, 'YYYY-MM-DD'):
            self.record(due='Friday')
        self.assertEqual(self.record(direction='mine', event_id=self.mine, what='send the deck')['status'], 'open')

    def test_when_each_kind_is_checked(self):
        check = lambda **args: self.row(self.app().action('promise', {'event_id': self.mine, 'direction': 'mine', 'who': args.pop('who'),
                                                                       'what': 'send the deck', **args})['id'])['check_at']
        # Mine: the morning before it's due (08:30 Brussels); due today or tomorrow, three hours from now at the earliest.
        self.assertEqual(check(who='Ann', due='2026-10-23'), '2026-10-22T06:30:00+00:00')
        self.assertEqual(check(who='Al', due='2026-10-20'), '2026-10-19T12:00:00+00:00')
        self.assertEqual(check(who='Bo', due='2026-10-19'), '2026-10-19T12:00:00+00:00')
        self.assertEqual(check(who='Cy'), '2026-10-22T06:30:00+00:00')
        # Theirs: the morning after their date; without one, a week after they said it.
        self.assertEqual(self.row(self.record(due='2026-10-23')['id'])['check_at'], '2026-10-24T06:30:00+00:00')
        self.assertEqual(self.row(self.record(who='Kim')['id'])['check_at'], '2026-10-26T07:30:00+00:00')  # winter time

    def reply(self, source_id, at, body, title='Re: Contract'):
        """Their reply in the promise's thread, with its own words; returns its event id."""
        self.store.commit_page('work', {}, [{**email(source_id, at, title=title), 'body': body}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]

    def logged(self, promise, kind):
        with self.store.connect() as db:
            return [r[0] for r in db.execute('SELECT detail FROM promise_log WHERE promise_id=? AND kind=?', (promise, kind))]

    def test_their_reply_alone_never_keeps_the_promise(self):
        """A reply in the thread is no sign it was kept (a "Sure", an auto-reply, part of it): it is noted once and the
        promise stays open, still listed for the review that reads that reply."""
        promise = self.record(what='send the signed contract and the invoice', due='2026-10-23')['id']
        reply = self.reply('part', '2026-10-20T10:00:00+00:00', 'Here is the signed contract. The invoice follows later.')
        self.at('2026-10-20T10:05:00+00:00')
        self.app().promise_step()
        self.app().promise_step()
        self.assertEqual(self.row(promise)['status'], 'open')
        self.assertEqual(self.logged(promise, 'replied'), [str(reply)])
        self.assertIn(f'#{promise} Sam Lee → you: send the signed contract and the invoice', self.store.promises_text())
        self.assertEqual([h['kind'] for h in self.store.promise_page(promise)['history']], ['said', 'noted', 'replied'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)

    def test_past_due_the_check_reads_their_reply_and_a_waiting_to_do_comes(self):
        promise = self.record(what='send the signed contract and the invoice', due='2026-10-23')['id']
        self.reply('part', '2026-10-20T10:00:00+00:00', 'Here is the signed contract. The invoice follows later.')
        pages = []
        app = self.app()
        app.promise_check_model = lambda config, text: pages.append(text) or json.dumps([{'promise': promise, 'state': 'open'}])
        self.at('2026-10-24T07:00:00+00:00')
        app.promise_step()
        self.assertEqual(len(pages), 1)
        self.assertIn('The invoice follows later.', pages[0])
        self.assertIn('delivers only part of what was promised', pages[0])
        card = next(s for s in self.store.snapshot([])['suggestions'] if s['dedupe_key'] == f'promise:{promise}')
        self.assertEqual(card['title'], 'Waiting on Sam Lee: send the signed contract and the invoice')
        self.assertEqual(self.row(promise)['status'], 'carded')

    def test_a_reply_on_their_promises_to_do_cancels_the_nudge_and_keeps_it_open(self):
        promise = self.record(due='2026-10-23')['id']
        self.at('2026-10-24T07:00:00+00:00')
        self.app().promise_step()
        card = self.row(promise)['suggestion_id']
        with self.store.connect() as db:
            # Its nudge, waiting to go out
            db.execute("INSERT INTO deliveries(suggestion_id,status,updated_at) VALUES(?,'queued',?) "
                       "ON CONFLICT(suggestion_id) DO UPDATE SET status='queued',message_id=NULL", (card, '2026-10-24T07:00:00+00:00'))
        self.reply('sure', '2026-10-24T08:00:00+00:00', 'Sure')
        self.at('2026-10-24T08:05:00+00:00')
        for _ in range(2):
            with self.store.connect() as db:
                self.store.settle_awaiting(db)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM deliveries WHERE suggestion_id=?', (card,)).fetchone()[0], 'cancelled')
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND id LIKE 'wrote-again:%'", (card,)).fetchone()[0], 1)
            chat = json.dumps(self.app().card_chat_service(db, card), ensure_ascii=False)
        self.assertEqual(chat.count('"They wrote again"'), 1)
        self.assertIn(self.card_status(card), ('pending', 'accepted', 'prepared'))
        self.assertEqual(self.store.promise_page(promise)['state'], 'card')
        self.assertNotIn(promise, [p['id'] for p in self.store.promises() if p['state'] == 'kept'])

    def test_a_reply_that_delivers_it_all_closes_it_when_the_review_says_kept(self):
        promise = self.record(what='send the signed contract and the invoice', due='2026-10-23')['id']
        reply = self.reply('all', '2026-10-20T10:00:00+00:00', 'Attached: the signed contract and the invoice.')
        self.at('2026-10-20T10:05:00+00:00')
        self.app().promise_step()
        # The review that reads the reply: kept, with the message that shows it
        self.app().action('promise', {'id': promise, 'status': 'kept', 'reason': 'Sam sent the contract and the invoice', 'event_ids': [reply]})
        self.at('2026-10-24T07:00:00+00:00')
        self.app().promise_step()
        self.assertEqual(self.row(promise)['status'], 'kept')
        self.assertEqual(self.store.promise_page(promise)['state'], 'kept')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)

    def test_a_chat_promise_stays_open_when_they_write_again(self):
        chat = lambda source_id, at, mine=False: {'account_id': 'work', 'source_id': source_id, 'kind': 'whatsapp.message', 'occurred_at': at,
                                                  'title': 'Pat', 'body': 'sure' if mine else 'Can you check both paints?', 'deleted': False,
                                                  'metadata': {'chat_id': 'pat@s.whatsapp.net', 'from_me': mine, 'sender_id': None if mine else 'pat@s.whatsapp.net'}}
        self.store.commit_page('work', {}, [chat('ask', '2026-10-19T08:40:00+00:00'), chat('yes', '2026-10-19T08:41:00+00:00', mine=True)])
        with self.store.connect() as db:
            ask, yes = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id IN ('ask','yes') ORDER BY source_id")]
        # A bare "sure" to a request is the owner's promise; the request says what.
        mine = self.app().action('promise', {'direction': 'mine', 'event_id': yes, 'who': 'Pat', 'what': 'check both paints'})['id']
        theirs = self.app().action('promise', {'direction': 'theirs', 'event_id': ask, 'who': 'Pat', 'what': 'send the paint colors'})['id']
        self.assertIsNone(self.row(theirs)['watch'])
        self.store.commit_page('work', {}, [chat('later', '2026-10-20T10:00:00+00:00')])
        self.app().promise_step()
        self.assertEqual((self.row(mine)['status'], self.row(theirs)['status']), ('open', 'open'))

    def test_an_open_promise_becomes_a_prepared_card_when_due(self):
        # The owner's the morning before its day (Wednesday for Thursday), theirs the morning after theirs
        theirs = self.record(due='2026-10-23')['id']
        mine = self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Alex', 'what': 'send the Q3 deck', 'due': '2026-10-22'})['id']
        self.at('2026-10-20T07:00:00+00:00')
        self.app().promise_step()
        self.assertEqual(self.row(mine)['status'], 'open')
        self.at('2026-10-21T07:00:00+00:00')
        self.app().promise_step()
        card = self.store.snapshot([])['suggestions'][0]
        self.assertEqual((card['title'], card['due'], card['dedupe_key']), ('Send the Q3 deck for Alex', '2026-10-22', f'promise:{mine}'))
        # The title says what; the one line adds only who and when, never the title again
        self.assertEqual(card['body'], 'You promised Alex on Mon, Oct 19 to do this by Thu, Oct 22. Nothing shows it done yet.')
        self.assertEqual(card['owner_step'], 0)
        self.assertEqual((card['status'], card['early']), ('accepted', 1))  # prepared ahead
        self.assertEqual(self.row(mine)['suggestion_id'], card['id'])
        self.at('2026-10-24T07:00:00+00:00')
        self.app().promise_step()
        waiting = next(s for s in self.store.snapshot([])['suggestions'] if s['dedupe_key'] == f'promise:{theirs}')
        self.assertEqual(waiting['title'], 'Waiting on Sam Lee: send the signed contract')
        self.assertIsNotNone(waiting['awaiting'])  # a late reply still cancels its nudge
        self.app().promise_step()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 2)

    def test_waiting_on_them_leads_with_the_owners_own_last_message(self):
        """"Waiting on Sam": what it waits on is the owner's last word in that thread (a reply, a nudge), so that one is
        the to-do's source ("Email to Sam Lee"); their promise comes second. In another thread it doesn't count."""
        self.store.commit_page('work', {}, [email('ask', '2026-10-19T08:10:00+00:00', sender='Sam Lee <sam@client.example>', thread='t9')])
        with self.store.connect() as db:
            ask = db.execute("SELECT id FROM events WHERE source_id='ask'").fetchone()[0]
        theirs = self.app().action('promise', {'direction': 'theirs', 'event_id': ask, 'who': 'Sam Lee', 'what': 'send the signed contract', 'due': '2026-10-23'})['id']
        self.at('2026-10-21T10:00:00+00:00')
        self.store.commit_page('work', {}, [email('nudge', '2026-10-20T09:00:00+00:00', sent=True, sender='sam@client.example', thread='t9', title='Re: Contract'),
                                            email('nudge2', '2026-10-21T09:00:00+00:00', sent=True, sender='sam@client.example', thread='t9', title='Re: Contract'),
                                            email('elsewhere', '2026-10-21T09:30:00+00:00', sent=True, sender='sam@client.example', thread='t2', title='Lunch')])
        with self.store.connect() as db:
            last = db.execute("SELECT id FROM events WHERE source_id='nudge2'").fetchone()[0]
        self.at('2026-10-24T07:00:00+00:00')
        self.app().promise_step()
        card = next(s for s in self.store.snapshot([])['suggestions'] if s['dedupe_key'] == f'promise:{theirs}')
        self.assertEqual(json.loads(card['event_ids'])[:2], [last, ask])
        self.assertRegex(card['source_line'], r'^Source: email to Sam Lee · ')
        self.assertIsNotNone(card['awaiting'])  # their reply still cancels its nudge

    def test_a_promise_joins_the_to_do_its_matter_already_has(self):
        """No second to-do for the same thing: a promise in a message or thread that already has a to-do goes with it.
        Open: it joins that one. Closed by the owner after promising: it closes with it. Theirs, came due after the
        owner closed it: that same to-do comes back, never a new one."""
        app = self.app()
        open_card = self.store.suggest('work:contract', 'Sam sends the contract', 'Body.', [self.theirs], 'now')
        theirs = self.record(due='2026-10-20')['id']
        self.at('2026-10-21T07:00:00+00:00')
        app.promise_step()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 1)
        self.assertEqual((self.row(theirs)['status'], self.row(theirs)['suggestion_id']), ('carded', open_card['id']))
        # The owner promised in the thread, then marked its to-do done: the promise is kept with it
        mine = app.action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Alex', 'what': 'send the Q3 deck', 'due': '2026-10-22'})['id']
        self.store.decide(open_card['id'], 'complete', '', 'done-1', 'dashboard')
        self.at('2026-10-22T07:00:00+00:00')
        app.promise_step()
        self.assertEqual(self.store.promises()[0]['state'], 'kept')
        self.assertEqual(self.row(mine)['suggestion_id'], open_card['id'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 1)
            self.assertEqual(db.execute('SELECT status FROM suggestions').fetchone()[0], 'completed')

    def test_their_promise_due_after_its_to_do_is_done_brings_that_one_back(self):
        card = self.store.suggest('work:contract', 'Sam agreed to send the contract', 'Body.', [self.theirs], 'now')
        self.store.decide(card['id'], 'complete', '', 'done-1', 'dashboard')
        promise = self.record(due='2026-10-22')['id']
        self.at('2026-10-23T07:00:00+00:00')
        self.app().promise_step()
        with self.store.connect() as db:
            rows = db.execute('SELECT id,status,title FROM suggestions').fetchall()
        self.assertEqual([(r['id'], r['status'], r['title']) for r in rows], [(card['id'], 'accepted', 'Waiting on Sam Lee: send the signed contract')])  # back, prepared ahead
        self.assertEqual(self.row(promise)['suggestion_id'], card['id'])

    def test_a_step_only_the_owner_can_do_leads_with_done_never_do_it(self):
        """Told the paint shop "we'll come by tomorrow afternoon": the review marks it as the owner's own step. The card
        leads with Done and offers Plan it (help around it), never Do it; its run is told it can't do the step itself."""
        mine = self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Sam at the paint shop',
                                             'what': 'come by in the afternoon for the paint order', 'due': '2026-10-20', 'owner_step': True})['id']
        self.assertEqual(self.row(mine)['owner_step'], 1)
        self.at('2026-10-20T07:00:00+00:00')
        app = self.app()
        app.config['prepare_ahead'] = False
        app.promise_step()
        card = self.store.snapshot([])['suggestions'][0]
        self.assertEqual(card['title'], 'Come by in the afternoon for the paint order for Sam at the paint shop')
        self.assertEqual(card['body'], 'You promised Sam at the paint shop on Mon, Oct 19 to do this by Tue, Oct 20. Nothing shows it done yet.')
        self.assertEqual((card['status'], card['owner_step']), ('pending', 1))
        labels = [b['label'] for block in machine_cards.controls(card)['blocks'] for b in block['buttons']]
        self.assertEqual(labels[:2], ['Mark done', 'Plan it'])
        self.assertNotIn('Do it', labels)
        prompt = machine_app_preparation.preparation_prompt({'job_id': 'j' * 32, 'suggestion_id': card['id'], 'owner_step': True})
        self.assertIn('only the owner can do themselves', prompt)
        self.assertNotIn('only the owner can do themselves', machine_app_preparation.preparation_prompt({'job_id': 'j' * 32, 'suggestion_id': card['id']}))
        # Someone else's promise is never the owner's own step, whatever the review says
        theirs = self.record(owner_step=True)['id']
        self.assertEqual(self.row(theirs)['owner_step'], 0)

    def test_the_review_marks_a_card_step_as_the_owners_and_can_take_it_back(self):
        app = self.app()
        made = app.action('suggest', {'dedupe_key': 'pickup', 'title': 'Pick up the parcel at the post office', 'body': 'It waits until Friday.',
                                      'event_ids': [self.theirs], 'owner_step': True, 'newer_checked': [self.mine]})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT owner_step FROM suggestions WHERE id=?', (made['id'],)).fetchone()[0], 1)
        app.action('suggest', {'dedupe_key': 'pickup-2', 'title': 'Have the parcel redelivered', 'body': 'Book a new delivery online.',
                               'event_ids': [self.theirs, self.mine], 'card_id': made['id'], 'owner_step': False})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT owner_step FROM suggestions WHERE id=?', (made['id'],)).fetchone()[0], 0)

    def test_reviews_off_a_due_promise_waits_without_a_card(self):
        # A new install's first look records promises; with reviews off none becomes a card or gets prepared.
        mine = self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Alex', 'what': 'send the Q3 deck', 'due': '2026-10-21'})['id']
        self.at('2026-10-21T07:00:00+00:00')
        off = self.app()
        off.config['review_worker'] = {'enabled': False}
        off.promise_step()
        self.assertEqual(self.row(mine)['status'], 'open')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM preparations').fetchone()[0], 0)
        self.app().promise_step()  # reviews on: it comes
        self.assertEqual(self.row(mine)['status'], 'carded')

    def test_cards_from_promises_are_capped_per_day(self):
        for n in range(7):
            self.record(who=f'Person {n}')
        self.at('2026-10-27T07:00:00+00:00')
        for _ in range(4):
            self.app().promise_step()
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM promises WHERE status='carded'").fetchone()[0], machine_app_promise_checks.PROMISE_CARDS_PER_DAY)

    def test_a_review_closes_or_moves_an_open_promise(self):
        promise = self.record(due='2026-10-23')['id']
        with self.assertRaisesRegex(ValueError, 'reason'):
            self.app().action('promise', {'id': promise, 'status': 'kept'})
        moved = self.app().action('promise', {'id': promise, 'due': '2026-10-30', 'reason': 'Sam asked for another week'})
        self.assertEqual(moved['check_at'], '2026-10-31T07:30:00+00:00')  # winter time by then
        self.app().action('promise', {'id': promise, 'status': 'kept', 'reason': 'The contract arrived on Slack'})
        self.assertEqual(self.row(promise)['status'], 'kept')
        with self.assertRaisesRegex(ValueError, 'no longer open'):
            self.app().action('promise', {'id': promise, 'status': 'dropped', 'reason': 'x'})

    def later(self, source='later', at='2026-10-20T08:00:00+00:00', **meta):
        self.store.commit_page('work', {}, [{**email(source, at), **meta}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]

    def test_the_message_that_makes_a_promise_never_keeps_it(self):
        # "He'll send it next week" was closed as kept with the message that said so (2026-12-24)
        promise, older = self.record(due='2026-10-23')['id'], self.later('older', '2026-10-18T08:00:00+00:00')
        for shown in ([self.theirs], [older], [self.theirs, older], [str(self.theirs)]):
            with self.subTest(shown=shown), self.assertRaisesRegex(ValueError, 'Leave the promise open.*card_id.*dropped.*later message'):
                self.app().action('promise', {'id': promise, 'status': 'kept', 'reason': 'Sam will send it', 'event_ids': shown})
        self.assertEqual((self.row(promise)['status'], self.row(promise)['note']), ('open', None))
        self.app().action('promise', {'id': promise, 'status': 'kept', 'reason': 'Sam sent it', 'event_ids': [self.theirs, self.later()]})
        self.assertEqual(self.row(promise)['status'], 'kept')

    def test_a_message_that_moved_it_does_not_keep_it_either(self):
        promise, moved = self.record(due='2026-10-23')['id'], self.later()
        self.app().action('promise', {'id': promise, 'due': '2026-10-30', 'event_id': moved, 'reason': 'Next week'})
        with self.assertRaisesRegex(ValueError, 'Leave the promise open'):
            self.app().action('promise', {'id': promise, 'status': 'kept', 'reason': 'Sam said so', 'event_ids': [moved]})

    def test_no_promise_after_all_is_dropped_with_its_own_message(self):
        promise = self.record()['id']
        self.app().action('promise', {'id': promise, 'status': 'dropped', 'reason': 'It was a plan', 'event_ids': [self.theirs]})
        self.assertEqual(self.row(promise)['status'], 'dropped')

    def test_the_owner_and_a_session_that_goes_on_still_close_it(self):
        promise = self.record()['id']
        self.store.update_promise({'id': promise, 'status': 'kept', 'event_ids': [self.theirs]}, source='dashboard')
        self.assertEqual(self.row(promise)['status'], 'kept')
        with self.store.connect() as db:
            db.execute("UPDATE events SET kind='claude_code.session' WHERE id=?", (self.theirs,))
            db.execute("UPDATE promises SET status='open' WHERE id=?", (promise,))
        self.store.update_promise({'id': promise, 'status': 'kept', 'reason': 'The session did it', 'event_ids': [self.theirs]})
        self.assertEqual(self.row(promise)['status'], 'kept')

    def test_only_the_owner_closes_from_the_dashboard(self):
        promise = self.record()['id']
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app().action('promise_close', {'id': promise, 'status': 'kept'})
        self.app().action('promise_close', {'id': promise, 'status': 'dropped'}, owner_dashboard=True)
        self.assertEqual(self.row(promise)['status'], 'dropped')
        self.assertIn('promise_close', machine_actions.OWNER_ACTIONS)

    def same_item(self, *same):
        """The small model's answer (machine/app/same_item.py), made up: these (removed, new) pairs are one task."""
        def check(kind, removed, new):
            return next((i for i, r in enumerate(removed) if (r, new) in same), None)
        self.store.same_item = check

    def test_the_owners_not_needed_stands_when_the_message_is_read_again_in_other_words(self):
        """Lasting knowledge (R2b): a review or a rebuild that reads the same message again, in other words or with
        another model, never reopens a promise the owner said Not needed to; another task from that message is kept,
        however many words it shares. A promise a review dropped holds nothing back."""
        self.same_item(('send the signed contract', 'get the signed contract over by Friday'))
        promise = self.record()['id']
        self.app().action('promise_close', {'id': promise, 'status': 'dropped'}, owner_dashboard=True)
        again = self.record(what='get the signed contract over by Friday')
        self.assertEqual((again['id'], again['status']), (promise, 'dropped'))
        self.assertIn('save only that other task, on its own', again['note'])  # a task that asks for more keeps the rest
        self.assertEqual(self.record(what='send the signed contract and the invoice')['status'], 'open')  # the model: another task
        mine = self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Owner', 'what': 'send the deck'})
        self.app().action('promise', {'id': mine['id'], 'status': 'dropped', 'reason': 'They called it off'})
        self.assertEqual(self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Owner',
                                                       'what': 'send the deck'})['status'], 'dropped')  # the same, not the owner's: as before
        self.assertEqual(self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Owner',
                                                       'what': 'share the deck'})['status'], 'open')

    def test_another_task_from_the_message_is_kept_after_not_needed(self):
        """The reviewer's case: "call Ann" closed as not needed holds back neither "send Ann the proposal" nor anything
        but itself, whatever words they share."""
        self.same_item()
        promise = self.record(who='Ann Lee', what='call Ann')['id']
        self.app().action('promise_close', {'id': promise, 'status': 'dropped'}, owner_dashboard=True)
        self.assertEqual(self.record(who='Ann Lee', what='send Ann the proposal')['status'], 'open')
        self.assertEqual(self.record(who='Ann Lee', what='call Ann')['id'], promise)  # the same words: still held back without the model

    def test_not_needed_on_its_to_do_stands_when_the_message_is_read_again(self):
        """Lasting knowledge (R2b): the owner's Not needed on the to-do a promise became holds as on its row."""
        self.same_item(('send the signed contract', 'get the signed contract over by Friday'))
        promise, card = self.carded()
        self.store.decide(card, 'reject', '', 'not-needed', 'dashboard')
        again = self.record(what='get the signed contract over by Friday')
        self.assertEqual((again['id'], again['status']), (promise, 'dropped'))

    def test_a_reject_that_is_not_the_owners_holds_nothing_back(self):
        """Only the owner's Not needed counts: a to-do The Machine closed itself (a review, a merge pass) does not keep
        the promise from being read again."""
        self.same_item(('send the signed contract', 'get the signed contract over by Friday'))
        promise, card = self.carded()
        self.store.decide(card, 'reject', '', 'not-owner', 'assistant')
        again = self.record(what='get the signed contract over by Friday')
        self.assertNotEqual(again['id'], promise)
        self.assertEqual(again['status'], 'open')

    def asked(self, card):
        """A to-do's status, and the owner's Do it on it with its note."""
        with self.store.connect() as db:
            decision = db.execute("SELECT choice,feedback,source FROM decisions WHERE suggestion_id=? AND id LIKE 'promise-ask:%'", (card,)).fetchone()
            queued = db.execute('SELECT status FROM preparations WHERE suggestion_id=?', (card,)).fetchone()
        return self.card_status(card), decision and tuple(decision), queued and queued[0]

    def test_nudge_makes_the_to_do_now_and_prepares_a_follow_up(self):
        """Nudge on someone else's promise, days before its date: the to-do it would get then comes now, with the
        owner's Do it, so its run drafts a short follow-up. Nothing goes out: the draft waits on the to-do."""
        promise = self.record(due='2026-10-30')['id']
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app().action('promise_todo', {'id': promise})
        done = self.app().action('promise_todo', {'id': promise}, owner_dashboard=True)
        self.assertEqual((self.row(promise)['status'], self.row(promise)['suggestion_id']), ('carded', done['card']))
        card = next(s for s in self.store.snapshot([])['suggestions'] if s['id'] == done['card'])
        self.assertEqual(card['title'], 'Waiting on Sam Lee: send the signed contract')
        self.assertIsNotNone(card['awaiting'])  # their reply still cancels its nudge
        self.assertEqual(self.asked(done['card']),
                         ('accepted', ('accept', 'Nudge them: a short follow-up where they promised it.', 'dashboard'), 'queued'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM deliveries WHERE message_id IS NOT NULL').fetchone()[0], 0)
        # Asked again: the same to-do opens, no second one and no second run
        self.assertEqual(self.app().action('promise_todo', {'id': promise}, owner_dashboard=True), {'id': promise, 'card': done['card'], 'existing': True})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 1)
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE id LIKE 'promise-ask:%'").fetchone()[0], 1)
        self.assertIn('promise_todo', machine_actions.OWNER_ACTIONS)
        self.assertIn('promise_todo', machine_actions.DASHBOARD_ACTIONS)

    def test_do_it_on_the_owners_promise_prepares_its_to_do_or_opens_the_one_it_has(self):
        mine = self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Alex', 'what': 'send the Q3 deck', 'due': '2026-10-29'})['id']
        done = self.app().action('promise_todo', {'id': mine}, owner_dashboard=True)
        self.assertFalse(done['existing'])
        self.assertEqual(self.asked(done['card']), ('accepted', ('accept', '', 'dashboard'), 'queued'))
        # One whose matter has an open to-do already: that one opens, as it is
        open_card = self.store.suggest('work:contract', 'Sam sends the contract', 'Body.', [self.theirs], 'now')
        theirs = self.record()['id']
        self.assertEqual(self.app().action('promise_todo', {'id': theirs}, owner_dashboard=True), {'id': theirs, 'card': open_card['id'], 'existing': True})
        self.assertEqual(self.asked(open_card['id']), ('pending', None, None))
        # A closed one has nothing to do
        self.app().action('promise_close', {'id': mine, 'status': 'dropped'}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'no longer open'):
            self.app().action('promise_todo', {'id': mine}, owner_dashboard=True)

    def test_the_list_follows_the_card(self):
        promise = self.record(due='2026-10-20')['id']
        self.at('2026-10-21T07:00:00+00:00')
        self.app().promise_step()
        listed = {p['id']: p for p in self.store.snapshot([])['promises']}
        self.assertEqual(listed[promise]['state'], 'card')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed'")
        self.assertEqual(self.store.promises()[0]['state'], 'kept')

    def carded(self):
        """A promise that is a to-do now: its id and its to-do's id."""
        promise = self.record(due='2026-10-20')['id']
        self.at('2026-10-21T07:00:00+00:00')
        self.app().promise_step()
        return promise, self.row(promise)['suggestion_id']

    def card_status(self, card):
        with self.store.connect() as db:
            return db.execute('SELECT status FROM suggestions WHERE id=?', (card,)).fetchone()[0]

    def test_the_owner_closes_a_promise_that_is_a_to_do_from_its_row(self):
        """Done or Drop on a promise that is a to-do now closes its to-do with it, so the two never disagree."""
        promise, card = self.carded()
        listed = self.store.promises()[0]
        self.assertEqual((listed['state'], listed['suggestion_id']), ('card', card))  # "a to-do now" opens this one
        self.app().action('promise_close', {'id': promise, 'status': 'kept'}, owner_dashboard=True)
        self.assertEqual((self.card_status(card), self.store.promises()[0]['state']), ('completed', 'kept'))
        with self.assertRaisesRegex(ValueError, 'closed already'):
            self.app().action('promise_close', {'id': promise, 'status': 'dropped'}, owner_dashboard=True)
        other = self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Alex', 'what': 'send the Q3 deck', 'due': '2026-10-22'})['id']
        self.at('2026-10-22T07:00:00+00:00')
        self.app().promise_step()
        self.app().action('promise_close', {'id': other, 'status': 'dropped'}, owner_dashboard=True)
        self.assertEqual(self.card_status(self.row(other)['suggestion_id']), 'rejected')
        self.assertEqual({p['id']: p['state'] for p in self.store.promises()}[other], 'dropped')

    def test_a_promise_follows_the_to_do_it_was_merged_into(self):
        promise, card = self.carded()
        other = self.store.suggest('work:deck', 'Send Sam the contract', 'Body.', [self.mine], 'now')['id']
        with self.store.connect() as db:  # what merge_answer leaves behind
            db.execute("UPDATE suggestions SET status='rejected',closed_from=status WHERE id=?", (card,))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('m1',?,'merge','','dashboard',?)", (card, timeutil.now()))
            db.execute('INSERT INTO suggestion_keys(dedupe_key,suggestion_id,created_at) VALUES(?,?,?)', (f'promise:{promise}', other, timeutil.now()))
        listed = self.store.promises()[0]
        self.assertEqual((listed['state'], listed['suggestion_id']), ('card', other))
        self.assertEqual(self.store.promise_page(promise)['card']['id'], other)
        self.store.decide(other, 'complete', '', 'done-other', 'dashboard')
        self.assertEqual(self.store.promises()[0]['state'], 'kept')

    def test_a_promise_whose_to_do_is_gone_is_open_again(self):
        promise, card = self.carded()
        with self.store.connect() as db:
            db.execute('PRAGMA foreign_keys=OFF')
            db.execute('DELETE FROM suggestions WHERE id=?', (card,))
        listed = self.store.promises()[0]
        self.assertEqual((listed['state'], listed['suggestion_id']), ('open', None))  # never "a to-do now" without one
        self.app().action('promise_close', {'id': promise, 'status': 'kept'}, owner_dashboard=True)
        self.assertEqual(self.row(promise)['status'], 'kept')

    def test_the_machine_seeing_it_done_closes_the_promise_and_its_to_do(self):
        """The Machine saw a promise's to-do done (looks_handled): the to-do goes to Done and the promise closes, with a
        short line saying so. Reopened by the owner, it stays theirs."""
        promise, card = self.carded()
        self.store.looks_handled(card, 'Sam sent the signed contract', [self.theirs])
        self.app().promise_step()
        self.assertEqual(self.card_status(card), 'completed')
        listed = self.store.promises()[0]
        self.assertEqual((listed['state'], listed['note']), ('kept', 'The Machine saw it done: Sam sent the signed contract.'))
        self.assertIn('seen', [h['kind'] for h in self.store.promise_page(promise)['history']])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT source FROM decisions WHERE suggestion_id=? AND choice='complete'", (card,)).fetchone()[0], 'assistant')
        self.store.decide(card, 'reopen', '', 'reopen-1', 'dashboard')
        self.app().promise_step()
        self.assertNotEqual(self.card_status(card), 'completed')
        self.assertEqual(self.store.promises()[0]['state'], 'card')

    def test_a_run_that_only_judged_it_done_closes_neither(self):
        """A promise's to-do whose run saved "already done" with no message behind it: the to-do looks done for the
        owner, and neither it nor the promise closes on that judgment alone."""
        promise, card = self.carded()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE id=?", (json.dumps({'state': 'already_done'}), card))
        self.app().promise_step()
        self.assertEqual(self.card_status(card), 'prepared')
        self.assertEqual(self.store.promises()[0]['state'], 'card')
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND choice='complete'", (card,)).fetchone())

    def test_reviews_see_the_open_promises_and_how_to_record_them(self):
        self.record(due='2026-10-23')
        self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Alex', 'what': 'send the Q3 deck'})
        text = self.store.promises_text()
        self.assertIn('Sam Lee → you: send the signed contract (due Fri, Oct 23; said Mon, Oct 19', text)
        self.assertIn('you → Alex: send the Q3 deck (no date;', text)
        prompt = machine_prompts_review.review_prompt('run', ['work'], promises=text)
        self.assertIn('record it with promise', prompt)
        self.assertIn('Open promises (the owner\'s and those made to them):\n- #', prompt)
        self.assertNotIn('Open promises', machine_prompts_review.review_prompt('run', ['work']))

    def test_weekly_recap_leaves_out_settled_and_undated_promises(self):
        promise = self.record(due='2026-10-16')['id']
        self.app().action('promise', {'direction': 'mine', 'event_id': self.mine, 'who': 'Alex', 'what': 'send the Q3 deck'})
        self.app().action('promise_close', {'id': promise, 'status': 'kept'}, owner_dashboard=True)
        recap = machine_app_recap.weekly_recap(self.store, {'accounts': [GMAIL]}, dt.datetime.fromisoformat('2026-10-23T15:00:00+00:00'))
        self.assertNotIn('Sam Lee', recap)  # kept: nothing left to do
        self.assertNotIn('Alex', recap)  # open, but without a date it isn't due yet

    def test_cli_lists_open_promises(self):
        self.record(due='2026-10-23')
        out = io.StringIO()
        with patch.object(cli, 'load_config', return_value={}), patch.object(cli, 'call', return_value={'promises': self.store.promises()}), redirect_stdout(out):
            cli.main(['promises'])
        self.assertIn('Promised to you (1)\n  #1  Sam Lee: send the signed contract · due Fri, Oct 23', out.getvalue())

    def test_a_slack_sender_known_only_by_id_shows_by_name(self):
        # A Slack message carries only its sender's member id; users.info gave the name (identity_names)
        dm = {'account_id': 'slack', 'source_id': 'D0CHANNEL1:1793023194.394409', 'kind': 'slack.message', 'occurred_at': '2026-10-19T08:40:00+00:00',
              'title': '#DM U0TEAMMATE: can you keep the old routes working', 'body': 'I will keep redirects from the old routes.', 'deleted': False,
              'metadata': {'channel_id': 'D0CHANNEL1', 'channel_name': 'DM U0TEAMMATE', 'user_id': 'U0TEAMMATE', 'message_ts': '1793023194.394409'}}
        self.store.commit_page('slack', {}, [dm])
        self.store.remember_name('slack:U0TEAMMATE', 'Robin Example', 'robin@example.com')
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE kind='slack.message'").fetchone()[0]
        [row] = self.store.events(['slack'], event_ids=[event])
        self.assertEqual((row['metadata']['sender_display'], row['metadata']['channel_name'], row['title']),
                         ('Robin Example', 'DM Robin Example', '#DM Robin Example: can you keep the old routes working'))
        _, pages = self.store.review_claim([row])
        self.assertEqual(pages[0][0]['metadata']['sender_display'], 'Robin Example')  # what the review reads
        saved = self.record(event_id=event, who='Slack teammate U0TEAMMATE', what='keep redirects from the old routes')
        self.assertEqual(self.row(saved['id'])['who'], 'Robin Example')
        with self.store.connect() as db:  # one noted before this fix
            db.execute("UPDATE promises SET who='Slack teammate U0TEAMMATE' WHERE id=?", (saved['id'],))
        self.assertEqual([p['who'] for p in self.store.promises()], ['Robin Example'])
        self.assertEqual(self.store.promise_page(saved['id'])['who'], 'Robin Example')
        self.assertEqual(machine_sources_slack.slack_ids_named(None, 'U0UNKNOWN1 said it', {}), 'U0UNKNOWN1 said it')  # an unknown id stays

    def test_a_sender_noted_by_number_or_address_shows_by_name(self):
        # The review noted a WhatsApp promise by the sender's graph id, so Promises said "From wa:32470000999"
        chat = {'account_id': 'phone', 'source_id': 'MSG1', 'kind': 'whatsapp.message', 'occurred_at': '2026-10-19T08:40:00+00:00',
                'title': 'Robin Example: can you pick up the kids at 5', 'body': 'Can you pick up the kids at 5?', 'deleted': False,
                'metadata': {'chat_id': '32470000999@s.whatsapp.net', 'from': 'Robin Example', 'from_me': False}}
        self.store.commit_page('phone', {}, [chat])
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE kind='whatsapp.message'").fetchone()[0]
            for node, name in (('wa:32470000999', 'Robin Example'), ('email:sam@client.example', 'Sam Lee')):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                           (node, name, json.dumps({'identifiers': [node]})))
        saved = self.record(event_id=event, who='wa:32470000999', what='pick up the kids at 5')
        self.assertEqual(self.row(saved['id'])['who'], 'Robin Example')
        # noted before this fix, and the forms a review may read off a message
        for who, shown in (('wa:32470000999', 'Robin Example'), ('32470000999@s.whatsapp.net', 'Robin Example'),
                           ('sam@client.example', 'Sam Lee'), ('wa:32470000888', '+32470000888'), ('Robin', 'Robin')):
            with self.store.connect() as db:
                db.execute('UPDATE promises SET who=? WHERE id=?', (who, saved['id']))
            self.assertEqual(([p['who'] for p in self.store.promises()], self.store.promise_page(saved['id'])['who']), ([shown], shown), who)


if __name__ == '__main__':
    unittest.main()
