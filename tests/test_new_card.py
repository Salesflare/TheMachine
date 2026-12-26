"""New card: a card the owner makes themselves is a normal card, made through the same Store.suggest() as the review's,
with origin 'owner' and their words kept. The review fills it in but never dismisses it, folds it into another card or
rewrites their words; a same-matter card is offered as a merge the owner decides. Creating one sends nothing. Old
cards and an upgrade from the schema before this change are unaffected."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from pinned import pinned
from seams import patch_everywhere  # noqa: E402
import datetime as dt
from machine.graph import core as graph
import machine.actions as machine_actions
import machine.delivery.deliver as machine_delivery_deliver
import machine.delivery.telegram as machine_delivery_telegram
import machine.main as machine_main
import subprocess
from machine import timeutil


ACCOUNTS = [{'id': 'w', 'boundary': 'work:acme.example'}, {'id': 'p', 'boundary': 'personal:pat@home.example'}]


def mail(source_id, thread='t1', sender='Sam Lee <sam@client.example>', when='2026-10-20T09:00:00+00:00', title='Contract'):
    return {'account_id': 'w', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': when, 'title': title,
            'body': 'Could you send the signed contract?', 'metadata': {'from': sender, 'to': 'pat@acme.example', 'thread_id': thread},
            'deleted': False}


class Daytime(dt.datetime):
    @classmethod
    def now(cls, tz=None):
        return cls(2026, 10, 21, 10, 0, tzinfo=tz or dt.timezone.utc)


class NewCard(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'prepare_ahead': True}

    def mail_id(self, source_id):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]

    def new(self, **args):
        return self.app.action('card_new', {'text': 'Send Pat the signed contract', **args}, owner_dashboard=True)

    def test_add_asked_again_after_a_lost_answer_is_one_to_do(self):
        form = {'draft': 'ab' * 8, 'scope': 'work'}
        first = self.new(**form)
        self.assertEqual(self.new(**form)['id'], first['id'])
        weekly = self.new(text='Send the report', repeat='weekly', draft='cd' * 8)
        again = self.new(text='Send the report', repeat='weekly', draft='cd' * 8)
        self.assertEqual((again['id'], again['repeats']), (weekly['id'], weekly['repeats']))
        with self.store.connect() as db:
            counts = [db.execute(f'SELECT count(*) FROM {table}').fetchone()[0] for table in ('suggestions', 'recurring_series')]
        self.assertEqual(counts, [2, 1])
        # changed before it was added again, or the same words in another form: a to-do of its own, nothing typed is lost
        self.assertNotEqual(self.new(**form, text='Send Pat the signed contract and the deck')['id'], first['id'])
        self.assertNotEqual(self.new(**{**form, 'draft': 'ef' * 8})['id'], first['id'])
        # asked twice at once: the second finds the first one's
        seen, made = [], self.app.card_new_made
        self.app.card_new_made = lambda sid: made(sid) if seen else seen.append(sid)
        self.assertEqual(self.new(**form)['id'], first['id'])
        self.assertEqual(len(seen), 1)

    def review(self, **args):
        return self.app.action('suggest', {'dedupe_key': 'w:contract', 'title': 'Send the signed contract to Sam',
                                           'body': 'Sam asked for it on Monday. I can draft the email.', 'when': 'now', **args})

    def row(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def delivery(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM deliveries WHERE suggestion_id=?', (sid,)).fetchone())

    def test_a_card_made_to_do_now_is_taken_on_and_the_move_is_in_its_history(self):
        made = self.store.owner_card('Invite Pat to the team', ACCOUNTS[0]['id'], accepted=True)
        self.assertEqual(self.row(made['id'])['status'], 'accepted')
        with self.store.connect() as db:
            moves = [tuple(r) for r in db.execute('SELECT from_status,to_status,reason FROM todo_moves WHERE suggestion_id=?', (made['id'],))]
        self.assertEqual(moves, [('pending', 'accepted', 'owner_do_it')])

    def test_a_new_card_goes_through_the_same_suggest_as_the_reviews(self):
        real = machine_main.Store.suggest
        with patch.object(machine_main.Store, 'suggest', autospec=True, side_effect=real) as suggest:
            made = self.new(scope='work', due='2026-10-30')
        suggest.assert_called_once()
        card = self.row(made['id'])
        self.assertEqual((card['origin'], card['owner_words'], card['title'], card['status'], card['due']),
                         ('owner', 'Send Pat the signed contract', 'Send Pat the signed contract', 'pending', '2026-10-30'))
        self.assertEqual(json.loads(card['account_ids']), ['w'])
        # Its evidence is the owner's own signal, left for the next review, on the chosen account
        with self.store.connect() as db:
            event = dict(db.execute('SELECT * FROM events WHERE id=?', (made['event_id'],)).fetchone())
        self.assertEqual((event['kind'], event['account_id'], event['analyzed_version'], event['source_id']), ('owner.card', 'w', 0, 'owner:' + made['id']))
        self.assertEqual(json.loads(event['metadata'])['card_id'], made['id'])
        self.assertEqual(json.loads(card['event_ids']), [made['event_id']])
        # A normal card in every list: the dashboard shows it with its scope, and it can be snoozed and done like any
        self.store.accounts = self.app.config['accounts']
        snapshot = self.store.snapshot([])
        shown = next(s for s in snapshot['suggestions'] if s['id'] == made['id'])
        self.assertEqual((shown['origin'], shown['scope']), ('owner', 'work'))
        self.store.decide(made['id'], 'snooze', '', 'd-snooze', 'dashboard', snooze_option='1w')
        self.assertEqual(self.row(made['id'])['status'], 'snoozed')
        self.store.decide(made['id'], 'complete', '', 'd-done', 'dashboard')
        self.assertEqual(self.row(made['id'])['status'], 'completed')

    def test_a_due_time_is_kept_with_its_day(self):
        made = self.new(due='2026-10-27', due_at='2026-10-27T15:00:00+01:00')
        card = self.row(made['id'])
        self.assertEqual((card['due'], card['due_at']), ('2026-10-27', '2026-10-27T14:00+00:00'))
        self.store.accounts = self.app.config['accounts']
        shown = next(s for s in self.store.snapshot([])['suggestions'] if s['id'] == made['id'])
        self.assertEqual(shown['due_at'], '2026-10-27T14:00+00:00')  # the dashboard shows the time
        self.assertIsNone(self.row(self.new(due='2026-10-30')['id'])['due_at'])  # a day alone stays a day
        for bad, error in (({'due': 'Friday'}, 'YYYY-MM-DD'), ({'due': '2026-10-27', 'due_at': '2026-10-27T15:00'}, 'offset'),
                           ({'due_at': '2026-10-27T15:00:00+01:00'}, 'goes with due')):
            with self.assertRaisesRegex(ValueError, error):
                self.new(**bad)

    def test_scope_and_attachments_choose_the_account(self):
        self.assertEqual(json.loads(self.row(self.new(scope='personal')['id'])['account_ids']), ['p'])
        self.store.commit_page('w', {}, [mail('m1')])
        attached = self.new(text='Answer Sam', attach=[self.mail_id('m1')])
        card = self.row(attached['id'])
        self.assertEqual(json.loads(card['event_ids']), [attached['event_id'], self.mail_id('m1')])
        self.assertEqual(json.loads(card['account_ids']), ['w'])
        self.assertRegex(card['source_line'], r'^Source: email from Sam Lee')
        with self.assertRaisesRegex(ValueError, 'no longer there'):
            self.new(attach=[999])
        with self.assertRaisesRegex(ValueError, 'what needs doing'):
            self.new(text='   ')
        with self.assertRaisesRegex(ValueError, 'under 2000'):
            self.new(text='x' * 2001)

    def test_only_the_owner_on_the_dashboard_makes_renames_or_merges_cards(self):
        for name in ('card_new', 'card_rename', 'card_merge'):
            self.assertIn(name, machine_actions.OWNER_ACTIONS)
            with self.assertRaisesRegex(ValueError, 'by the owner, on the dashboard'):
                self.app.action(name, {'text': 'x', 'suggestion_id': 'x', 'title': 'x', 'decision_id': 'x'})

    def test_a_long_text_keeps_every_word_and_gets_a_short_title(self):
        text = 'Book the venue for the Acme offsite in March, ' + 'with room for forty people and a quiet corner for calls, ' * 4 + 'and ask Sam.\nBudget is tight.'
        card = self.row(self.new(text=text)['id'])
        self.assertLessEqual(len(card['title']), 90); self.assertTrue(card['title'].endswith('…'))
        self.assertEqual(card['owner_words'], text)
        self.assertLessEqual(len(card['body']), 700)

    def test_the_review_fills_it_in_and_keeps_their_words_where_they_put_it(self):
        made = self.new(due='2026-10-30')
        self.store.decide(made['id'], 'snooze', '', 'd1', 'dashboard', snooze_option='1w')
        filled = self.review(event_ids=[made['event_id']], due='2026-11-15', project='Acme renewal')
        self.assertEqual(filled['id'], made['id']); self.assertTrue(filled['owner_card'])
        card = self.row(made['id'])
        self.assertEqual(card['title'], 'Send the signed contract to Sam')
        self.assertEqual(card['body'], 'Sam asked for it on Monday. I can draft the email.')
        self.assertEqual(card['owner_words'], 'Send Pat the signed contract')  # their words stay
        self.assertEqual(card['due'], '2026-10-30')  # their date stands
        self.assertEqual(card['status'], 'snoozed')  # their own signal isn't news: it stays snoozed
        self.assertEqual(card['project'], 'Acme renewal')
        self.assertEqual(self.delivery(made['id'])['status'], 'not_sent')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 1)

    def test_separate_cannot_split_the_owners_signal_off_into_a_second_card(self):
        made = self.new()
        again = self.review(event_ids=[made['event_id']], separate=True, dedupe_key='other')
        self.assertEqual(again['id'], made['id'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 1)

    def test_a_calendar_event_ahead_is_context_for_an_owner_card_not_news(self):
        # The meeting's date lies ahead, but the event was on the Machine before the owner made the to-do: the review's
        # fill links it as context, so the to-do stays as they left it and nothing reaches them as news.
        event = {'account_id': 'w', 'source_id': 'cal1', 'kind': 'calendar.event', 'occurred_at': '2099-01-15T18:30:00+00:00',
                 'title': 'Club evening', 'body': '', 'metadata': {'organizer': {'email': 'pat@acme.example'}}, 'deleted': False}
        self.store.commit_page('w', {}, [event])
        made = self.new(text='Mail the members about the club evening')
        self.review(event_ids=[made['event_id'], self.mail_id('cal1')], card_id=made['id'], dedupe_key='owner:club')
        with self.store.connect() as db:
            said = [r[0] for r in db.execute("SELECT feedback FROM decisions WHERE suggestion_id=? AND choice='update'", (made['id'],))]
        self.assertTrue(said and said[0].startswith('Filled in by the review'), said)
        self.assertEqual(self.delivery(made['id'])['status'], 'not_sent')
        # A message that reached the Machine after they made it is news, whatever its date says
        self.store.commit_page('w', {}, [mail('m9', thread='t9', when='2099-01-10T09:00:00+00:00')])
        self.review(event_ids=[made['event_id'], self.mail_id('m9')], card_id=made['id'], dedupe_key='owner:club', separate=True)
        with self.store.connect() as db:
            said = [r[0] for r in db.execute("SELECT feedback FROM decisions WHERE suggestion_id=? AND choice='update' ORDER BY created_at", (made['id'],))]
        self.assertTrue(said[-1].startswith('Updated with a new signal'), said)

    def test_the_review_never_dismisses_an_owner_card(self):
        made = self.new()
        self.review(event_ids=[made['event_id']])
        self.store.looks_handled(made['id'], 'Sam e-signed it on Tuesday', [made['event_id']])
        self.assertEqual(self.store.settle_faults('9.9'), [])
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE'); self.store.settle_awaiting(db); self.store.settle_ahead(db)
        card = self.row(made['id'])
        self.assertEqual(card['status'], 'pending')  # a hint first; it closes by itself only after a day
        with self.assertRaisesRegex(ValueError, 'owner'):
            self.app.action('decide', {'suggestion_id': made['id'], 'choice': 'reject', 'decision_id': 'agent-1'})

    def test_a_same_matter_card_is_offered_as_a_merge_never_merged_silently(self):
        self.store.commit_page('w', {}, [mail('m1')])
        other = self.review(event_ids=[1], dedupe_key='w:sam')
        made = self.new(text='Contract for Sam')
        offered = self.review(event_ids=[made['event_id']], card_id=other['id'])
        self.assertTrue(offered['merge_offered']); self.assertEqual(offered['id'], made['id'])
        mine, theirs = self.row(made['id']), self.row(other['id'])
        self.assertEqual((mine['status'], theirs['status']), ('pending', 'pending'))
        self.assertEqual(json.loads(mine['merge_offer'])['card_id'], other['id'])
        self.assertEqual(json.loads(theirs['event_ids']), [1])  # nothing moved
        # Keep both: the question stops for that pair, and the review is told so
        self.assertFalse(self.app.action('card_merge', {'suggestion_id': made['id'], 'merge': False, 'decision_id': 'k1'}, owner_dashboard=True)['merged'])
        self.assertFalse(self.review(event_ids=[made['event_id']], card_id=other['id'])['merge_offered'])
        self.assertTrue(json.loads(self.row(made['id'])['merge_offer'])['kept'])

    def test_an_owner_card_for_a_matter_that_already_has_a_card_asks_instead_of_making_a_second(self):
        # A review made a to-do from a mail (a promise to send an announcement); the owner then adds their own to-do for
        # it in other words. The review links that mail to it but names no card_id: suggest asks rather than fill a twin.
        self.store.commit_page('w', {}, [mail('m1', title='Club evening on the 9th')])
        other = self.review(event_ids=[1], dedupe_key='promise:7', title='Send the club evening announcement to the members',
                            project='Club evening')
        made = self.new(text='mail the members about Monday evening on Thursday')
        with self.assertRaisesRegex(ValueError, 'Not saved yet.*' + other['id']):
            self.review(event_ids=[made['event_id'], 1], card_id=made['id'], dedupe_key='owner:x', project='Club evening')
        self.assertIsNone(self.row(made['id'])['merge_offer'])
        # Same matter: the owner is asked, nothing merges by itself
        offered = self.review(event_ids=[made['event_id'], 1], card_id=other['id'], dedupe_key='owner:x')
        self.assertTrue(offered['merge_offered'])
        self.assertEqual(json.loads(self.row(made['id'])['merge_offer'])['card_id'], other['id'])
        self.assertEqual((self.row(made['id'])['status'], self.row(other['id'])['status']), ('pending', 'pending'))

    def test_an_owner_card_for_a_different_matter_is_filled_in_on_its_own(self):
        self.store.commit_page('w', {}, [mail('m1'), mail('m2', thread='t2', sender='Ana Diaz <ana@other.example>', title='Lunch')])
        other = self.review(event_ids=[1], dedupe_key='w:sam')
        made = self.new(text='Book lunch with Ana')
        # Nothing shared with the open card: filled in straight away
        filled = self.review(event_ids=[made['event_id'], 2], card_id=made['id'], dedupe_key='owner:lunch', title='Book lunch with Ana')
        self.assertEqual(filled['id'], made['id'])
        # Shared, but the review judged it a different matter: separate fills the owner's card, no second card, no merge
        again = self.review(event_ids=[made['event_id'], 1], card_id=made['id'], dedupe_key='owner:lunch', separate=True, title='Book lunch with Ana')
        self.assertEqual(again['id'], made['id'])
        self.assertIsNone(self.row(made['id'])['merge_offer'])
        self.assertEqual(self.row(other['id'])['status'], 'pending')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 2)

    def test_a_pair_the_owner_kept_apart_is_not_asked_again(self):
        self.store.commit_page('w', {}, [mail('m1')])
        other = self.review(event_ids=[1], dedupe_key='w:sam')
        made = self.new(text='Contract for Sam')
        self.review(event_ids=[made['event_id'], 1], card_id=other['id'])
        self.app.action('card_merge', {'suggestion_id': made['id'], 'merge': False, 'decision_id': 'k1'}, owner_dashboard=True)
        self.assertEqual(self.review(event_ids=[made['event_id'], 1], card_id=made['id'], dedupe_key='owner:c')['id'], made['id'])

    def test_merge_folds_the_owner_card_into_the_other_and_carries_their_words(self):
        self.store.commit_page('w', {}, [mail('m1')])
        other = self.review(event_ids=[1], dedupe_key='w:sam')
        made = self.new(text='Contract for Sam', due='2026-10-28')
        self.review(event_ids=[made['event_id']], card_id=other['id'])
        done = self.app.action('card_merge', {'suggestion_id': made['id'], 'merge': True, 'decision_id': 'm1'}, owner_dashboard=True)
        self.assertEqual(done, {'id': other['id'], 'merged': True, 'from': made['id']})
        kept, gone = self.row(other['id']), self.row(made['id'])
        self.assertEqual((kept['origin'], kept['owner_words'], kept['due'], kept['status']), ('owner', 'Contract for Sam', '2026-10-28', 'pending'))
        self.assertEqual(json.loads(kept['event_ids']), [1, made['event_id']])
        self.assertEqual(gone['status'], 'rejected')
        # The owner's signal now fills in the card it went into
        self.assertEqual(self.review(event_ids=[made['event_id']], dedupe_key='again')['id'], other['id'])
        chat = self.app.card_chat(made['id'])['items']
        self.assertIn('Merged into the other to-do', [i['text'] for i in chat if i['kind'] == 'event'])

    def test_creating_a_card_sends_nothing(self):
        self.store.commit_page('w', {}, [mail('m1')])
        made = self.new(attach=[1], scope='work')
        self.review(event_ids=[made['event_id']])
        with patch.object(dt, 'datetime', Daytime), patch_everywhere(machine_delivery_telegram, 'telegram') as telegram, patch.object(subprocess, 'run') as run:
            machine_delivery_deliver.deliver(self.store, {'telegram_owner': 'owner', 'accounts': ACCOUNTS})
        telegram.assert_not_called(); run.assert_not_called()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM action_jobs').fetchone()[0], 0)
            self.assertEqual(self.delivery(made['id'])['status'], 'not_sent')
        self.assertIsNone(self.row(made['id'])['deliver_after'])

    def test_a_draft_prepared_ahead_arrives_ready_like_any_card(self):
        made = self.new()
        filled = self.review(event_ids=[made['event_id']], prepare_ahead=True)
        self.assertTrue(filled['prepared_ahead'])
        self.assertEqual((self.row(made['id'])['status'], self.row(made['id'])['early']), ('accepted', 1))
        self.assertEqual(self.delivery(made['id'])['status'], 'queued')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM preparations WHERE suggestion_id=?', (made['id'],)).fetchone()[0], 'queued')

    def later_message_on_owner_card(self, *, inbox):
        self.app.config['inbox'] = inbox
        self.store.config = self.app.config
        with pinned('2026-10-21T10:00:00+00:00') as clock:
            self.store.commit_page('w', {}, [mail('m1')])
            sid = self.new(attach=[self.mail_id('m1')])['id']
            self.store.decide(sid, 'snooze', '', 'd1', 'dashboard', snooze_option='1w')
            self.assertEqual(self.row(sid)['status'], 'snoozed')
            clock.move(hours=1)
            self.store.commit_page('w', {}, [mail('m2', when=clock.at.isoformat(), title='Re: Contract')])
            self.assertEqual(self.row(sid)['status'], 'snoozed')  # a message alone never wakes it, with the Inbox on too
            back = self.review(event_ids=[self.mail_id('m2')], dedupe_key='w:reply')
            self.assertEqual(back['id'], sid)
            card = self.row(sid)
            self.assertEqual((card['status'], card['owner_words']), ('pending', 'Send Pat the signed contract'))
            self.assertIn(self.mail_id('m2'), json.loads(card['event_ids']))
            return back

    def test_a_later_message_is_news_for_the_owner_card(self):
        self.assertTrue(self.later_message_on_owner_card(inbox=False)['brought_back'])

    def test_with_the_inbox_on_the_review_brings_the_owner_card_back(self):
        # a to-do's snooze stays until its time or until a review finds the new message needs the owner on it: an
        # incoming message alone brings back only an Inbox-snoozed conversation, never the to-do
        back = self.later_message_on_owner_card(inbox=True)
        self.assertTrue(back['updated'])
        self.assertTrue(back['brought_back'])

    def test_the_chat_opens_with_their_words_and_the_card_shows_whom_it_is_about(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:pat@acme.example','person','Pat Example',1,1,'{}'),"
                       "('org:acme.example','org','Acme',1,1,'{}'),('project:1','project','Acme renewal',1,1,'{}')")
            db.execute("INSERT INTO projects(id,name,created_at) VALUES(1,'Acme renewal','2026-10-01')")
        made = self.new(about=['email:pat@acme.example', 'org:acme.example', 'project:1'])
        card = self.row(made['id'])
        self.assertEqual(card['project'], 'Acme renewal')
        with self.store.connect() as db:
            meta = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (made['event_id'],)).fetchone()[0])
            self.assertEqual([x['id'] for x in meta['about']], ['email:pat@acme.example', 'org:acme.example'])
            graph.build(db, self.app.config, timeutil.now())
            people, _ = graph.card_people(db, [made['event_id']])
            self.assertEqual([p['id'] for p in people], ['email:pat@acme.example'])
            self.assertIn(made['id'], [c['id'] for c in graph.open_between(db, 'org:acme.example').get('cards', [])])
        first = self.app.card_chat(made['id'])['items'][0]
        self.assertEqual((first['kind'], first['from'], first['mine'], first['text']), ('source', 'You', True, 'Send Pat the signed contract'))
        with self.assertRaisesRegex(ValueError, 'no longer in the Graph'):
            self.new(about=['email:nobody@acme.example'])

    def test_a_person_picked_in_new_todo_is_on_its_first_render(self):
        # The status right after New to-do (the one refresh the dashboard makes) shows the person picked in the form,
        # with no graph build in between; organizations and projects stay as they were
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:pat@acme.example','person','Pat Example',1,1,'{}'),"
                       "('org:acme.example','org','Acme',1,1,'{}')")
            graph._watch(db)
            edits = graph._edits(db)
        made = self.new(about=['email:pat@acme.example', 'org:acme.example'], scope='personal')
        self.store.accounts = self.app.config['accounts']
        shown = next(s for s in self.store.snapshot([])['suggestions'] if s['id'] == made['id'])
        self.assertEqual([(p['id'], p['name']) for p in shown['people']], [('email:pat@acme.example', 'Pat Example')])
        with self.store.connect() as db:
            rows = db.execute('SELECT node_id,probable,direct FROM graph_events WHERE event_id=?', (made['event_id'],)).fetchall()
            self.assertEqual([tuple(r) for r in rows], [('email:pat@acme.example', 0, 1)])
            self.assertGreater(graph._edits(db), edits)  # a build computing from an older read computes again
            graph.build(db, self.app.config, timeutil.now())  # the next build makes the same link: nothing changes on the card
            people, _ = graph.card_people(db, [made['event_id']])
        self.assertEqual([p['id'] for p in people], ['email:pat@acme.example'])
        # Without a person picked, nothing is linked by hand: the Machine's own links come with the build, as before
        plain = self.new(text='Book the venue')
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM graph_events WHERE event_id=?', (plain['event_id'],)).fetchone())

    def test_an_address_in_its_words_places_it_where_the_graph_has_that_person(self):
        # The person is found by the address the Graph holds for them (from their messages, or one the owner added in
        # Edit), stored as machine/graph/core.py stores it: identifiers, and info.emails as {'value', 'by'}
        from machine.app.new_cards import owner_card_area
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,?,?,?),(?,?,?,?,?,?)",
                       ('email:kai@freemail.example', 'person', 'Kai Rivera', 1, 1,
                        json.dumps({'identifiers': ['email:kai@freemail.example'], 'side': 'personal',
                                    'emails': [{'value': 'kai@freemail.example', 'by': 'messages'}]}),
                        'email:sam@client.example', 'person', 'Sam Lee', 1, 1,
                        json.dumps({'identifiers': ['email:sam@client.example'], 'accounts': ['w'], 'side': 'work',
                                    'emails': [{'value': 'sam@client.example', 'by': 'messages'}, {'value': 'sam.lee@home.example', 'by': 'owner'}]})))
            accounts = self.app.config['accounts']
            self.assertEqual(owner_card_area(db, accounts, [], 'Ask kai@freemail.example about Saturday'), ('p', []))
            self.assertEqual(owner_card_area(db, accounts, [], 'Send the deck to Sam.Lee@home.example'), ('w', []))
            # nobody the Graph knows by that address: open, as before
            self.assertCountEqual(owner_card_area(db, accounts, [], 'Ask nobody@freemail.example')[1], ['work:acme.example', 'personal'])

    def test_old_cards_are_unaffected(self):
        self.store.commit_page('w', {}, [mail('m1')])
        old = self.review(event_ids=[1], dedupe_key='w:sam')
        card = self.row(old['id'])
        self.assertEqual((card['origin'], card['owner_words'], card['title_suggested'], card['merge_offer']), (None, None, None, None))
        self.store.commit_page('w', {}, [mail('m2', when='2026-10-21T09:00:00+00:00', title='Re: Contract')])
        self.review(event_ids=[2], dedupe_key='w:sam2', title='Sam is waiting on the contract')
        self.assertEqual(self.row(old['id'])['title'], 'Sam is waiting on the contract')
        self.assertEqual(self.delivery(old['id'])['status'], 'queued')


class Upgrade(unittest.TestCase):
    def test_a_database_from_before_new_cards_upgrades_in_place(self):
        """The schema as it was: no origin, owner_words, title_suggested or merge_offer. Opening it adds them and
        leaves the cards as they were; then those cards work as before and new cards can be made."""
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'e.sqlite'
        store = machine_main.Store(path, protect=False)
        store.commit_page('w', {}, [mail('m1')])
        sid = store.suggest('w:sam', 'Send Sam the contract', 'Sam asked for it.', [1])['id']
        with sqlite3.connect(path) as db:
            db.execute('DROP INDEX suggestions_owner_created')  # it came after origin
            for column in ('origin', 'owner_words', 'title_suggested', 'merge_offer', 'title_source'):
                db.execute('ALTER TABLE suggestions DROP COLUMN ' + column)
            before = db.execute('SELECT * FROM suggestions').fetchall()
            columns_before = [r[1] for r in db.execute('PRAGMA table_info(suggestions)')]
        store = machine_main.Store(path)
        with store.connect() as db:
            columns = [r[1] for r in db.execute('PRAGMA table_info(suggestions)')]
            self.assertEqual(columns[:len(columns_before)], columns_before)
            self.assertEqual(set(columns) - set(columns_before), {'origin', 'owner_words', 'title_suggested', 'merge_offer', 'title_source'})
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
        self.assertEqual(tuple(row[c] for c in columns_before), tuple(before[0]))  # read through the app: opened if it sealed them
        self.assertEqual((row['title'], row['body'], row['origin']), ('Send Sam the contract', 'Sam asked for it.', None))
        app = object.__new__(machine_main.App); app.store = store; app.config = {'accounts': ACCOUNTS}
        self.assertEqual(app.action('card_new', {'text': 'Call Pat'}, owner_dashboard=True)['status'], 'pending')
        self.assertTrue(app.action('card_rename', {'suggestion_id': sid, 'title': 'Contract', 'decision_id': 'r1'}, owner_dashboard=True)['renamed'])


if __name__ == '__main__':
    unittest.main()
