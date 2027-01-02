"""The look back (machine/routines/look_further.py and App.look_further_step) without any model: which conversations it picks and which never, how it goes
on after a restart, what it costs at most, and the way from an old mail to a to-do with stand-ins for the two models. Made-up data."""
import datetime as dt
import json
import re
import unittest
from unittest import mock

import machine.main as machine_main
import test_findings_history as history_base
import test_handled_first as handled
from machine.routines import beside, finding_gate, further_leads, look_further
from machine.store import findings, history, look_back

OWNER = {'addresses': ['owner@example.com'], 'slack': ['UOWNER1']}
TODAY = dt.date(2026, 10, 19)
END, YEAR = '2026-10-12T09:00:00+00:00', '2025-10-19T09:00:00+00:00'


class Base(history_base.Base):
    def setUp(self):
        super().setUp()
        with self.store.connect() as db:
            db.execute('DELETE FROM events')

    def mail(self, name, at, thread=None, **more):
        self.older(name, at + 'T08:00:00+00:00', thread or name, **more)

    def chat(self, name, at, body, mine=False, chat='32470@s.whatsapp.net'):
        self.store.commit_page('work', None, [{'account_id': 'work', 'source_id': name, 'kind': 'whatsapp.message', 'occurred_at': at + 'T08:00:00+00:00', 'title': '', 'body': body,
                                             'deleted': False, 'metadata': {'chat_id': chat, 'from_me': mine, 'sender_name': 'Nora'}}], record_sync=False, history=True)

    def look(self, before=None, begin=YEAR, end=END):
        with self.store.connect() as db:
            return look_further.look(db, 'work', 'work', begin, end, before, OWNER, TODAY.isoformat())

    def names(self, found=None):
        found = found or self.look()
        with self.store.connect() as db:
            return [db.execute('SELECT source_id FROM events WHERE id=?', (ids[-1],)).fetchone()[0] for _, _, ids, *_ in found['picked']]


class Picks(Base):
    def test_what_waits_on_somebody_is_picked_and_what_was_answered_is_not(self):
        self.mail('hello', '2026-09-01', 't1', sent=True)
        self.mail('ask', '2026-09-02', 't1')                       # asked, never answered
        self.mail('ask2', '2026-09-03', 't2')
        self.mail('answer2', '2026-09-04', 't2', sent=True, body='Here it is.')  # answered: its last message is the owner's
        self.mail('promise', '2026-09-05', 't3', sent=True, body='I will send you the contract by September 12.')
        self.build()
        self.assertEqual(set(self.names()), {'ask', 'answer2', 'promise'})  # answer2 only as the owner's own last word, with what it answers

    def test_mailings_programs_groups_and_thanks_never(self):
        self.mail('noreply', '2026-09-03', who='no-reply@client.example')
        self.mail('hi', '2026-08-01', 'x', sent=True)
        self.mail('thanks', '2026-09-04', 'y', title='Re: Contract', body='Thanks, have a good weekend')
        crowd = handled.email('crowd', '2026-09-05T08:00:00+00:00', thread='crowd')
        crowd['metadata']['to'] = ', '.join(f'p{n}@client.example' for n in range(12))
        letter = handled.email('letter', '2026-09-06T08:00:00+00:00', thread='letter')
        letter['metadata']['list_unsubscribe'] = '<https://client.example/u>'
        self.store.commit_page('work', None, [crowd, letter], record_sync=False, history=True)
        self.build()
        self.assertEqual(set(self.names()) & {'noreply', 'thanks', 'crowd', 'letter'}, set())

    def test_what_code_has_no_words_for_is_read_too_only_later(self):
        self.mail('hi', '2026-08-01', 'a', sent=True, body='Jag skickar offerten.')
        self.mail('tack', '2026-08-02', 'a', body='Tack!')  # no day, amount or question that code knows
        self.mail('hi2', '2026-08-03', 'b', sent=True)
        self.mail('dated', '2026-08-04', 'b', body='Could you send it before October 20?')
        self.mail('hi3', '2026-08-05', 'c', sent=True, body='I will send the numbers by October 20.')
        self.mail('thanks', '2026-08-06', 'c', title='Re: Numbers', body='Great, thanks!')  # thanks for a promise is not the thing
        self.build()
        found = self.look()
        self.assertEqual(set(self.names(found)), {'tack', 'dated', 'thanks'})
        score = dict(zip(self.names(found), (s for s, _, _ in found['picked'])))
        self.assertGreater(score['dated'], score['thanks'])

    def test_a_stranger_is_read_too_later_and_with_a_word_about_it(self):
        self.mail('hi', '2026-08-01', 'a', sent=True)
        self.mail('known', '2026-09-01', 'b', body='Could you send it before October 20?')
        self.mail('once', '2026-09-02', 'c', who='seller@stranger.example', body='Could you send it before October 20?')
        self.mail('first', '2026-09-03', 'd', who='ann@harbor.example', body='Could you send it before October 20?')
        self.mail('again', '2026-09-04', 'e', who='ann@harbor.example', title='Re: The boat', body='Could you send it before October 20?')
        self.build()
        found = self.look()
        by = {name: p for name, p in zip(self.names(found), found['picked'])}
        self.assertEqual({n: p[3:] for n, p in by.items()}, {'hi': [], 'known': [], 'once': ['unknown'], 'first': ['unknown'], 'again': ['unknown']})
        self.assertGreaterEqual(by['known'][0], by['again'][0])
        self.assertGreater(by['again'][0], by['once'][0])
        rows = [[({'id': 1, 'kind': 'gmail.message', 'occurred_at': '2026-09-02T08:00:00+00:00', 'title': 'Hi', 'body': 'Hello', 'metadata': '{}'}, {})]]
        self.assertIn('C1 (the owner never wrote to this sender', look_further.ask(rows, TODAY, lambda _: False, (), {1: 'unknown'}))

    def test_a_support_conversation_counts_when_it_waits_for_the_owner_or_for_nobody(self):
        at = int(dt.datetime(2026, 9, 2, 8, tzinfo=dt.timezone.utc).timestamp())
        desk = lambda name, **meta: {'account_id': 'work', 'source_id': name, 'kind': 'intercom.conversation', 'occurred_at': '2026-09-02T08:00:00+00:00', 'title': 'Broken lid', 'deleted': False,  # noqa: E731
                                     'body': 'Could you send a new lid?', 'metadata': {'conversation_id': name, 'state': 'open', 'contact_email': f'{name}@buyer.example', 'last_author_type': 'user', 'customer_at': at, **meta}}
        answered = {'last_author_type': 'admin', 'last_admin_id': '5', 'team_reply': {'at': at + 60, 'admin_id': '5', 'name': 'Al'}}
        self.store.commit_page('work', None, [desk('open'), desk('colleague', admin_assignee_id='5', assignee_name='Al'), desk('answered', **answered),
                                              desk('closed', state='closed', team_closed={'at': at + 60, 'admin_id': '5'}), desk('mine', **{**answered, 'last_admin_id': '7'})], record_sync=False, history=True)
        self.build()
        with self.store.connect() as db:
            found = look_further.look(db, 'work', 'work', YEAR, END, None, {**OWNER, 'desk': ['7']}, TODAY.isoformat())
        self.assertEqual(set(self.names(found)), {'open', 'mine'})

    def test_who_the_owner_wrote_to_by_an_office_address_or_at_the_same_company_is_no_stranger(self):
        for n, (to, who) in enumerate((('office@heating.example', 'office@heating.example'), ('mette@freight.example', 'jonas@freight.example'), ('ann@gmail.com', 'bob@gmail.com'))):
            sent = handled.email(f'hi{n}', '2026-08-01T08:00:00+00:00', thread=f'a{n}', sent=True)
            sent['metadata']['to'] = to
            self.store.commit_page('work', None, [sent], record_sync=False, history=True)
            self.mail(f'new{n}', '2026-08-20', f'b{n}', who=who)
        self.build()
        found = self.look()
        self.assertEqual({n: p[3:] for n, p in zip(self.names(found), found['picked']) if n.startswith('new')}, {'new0': [], 'new1': [], 'new2': ['unknown']})

    def test_the_small_model_reads_the_end_of_a_long_mail_and_what_is_attached(self):
        e = lambda body, **meta: ({'id': 1, 'kind': 'gmail.message', 'occurred_at': '2026-09-01T08:00:00+00:00', 'title': 'News', 'body': body, 'metadata': json.dumps(meta)}, meta)  # noqa: E731
        long = 'It was a full month here. ' * 200 + 'Could you send me the form?\n\nOn Monday, Robin wrote:\n> Old words'
        text = look_further.ask([[e(long)], [e('As discussed.', attachments=[{'name': 'Quote valid until 31-12-2026.pdf'}])], [e('On Monday, Robin wrote:\n> Old words\nYes, please send it.')]], TODAY, lambda _: False)
        for there in ('Could you send me the form?', '[came with: document "Quote valid until 31-12-2026.pdf"]', 'Yes, please send it.'):
            self.assertIn(there, text)
        self.assertNotIn('Old words', text)
        self.assertLess(len(text), 7000)

    def test_a_chat_counts_each_turn_that_was_left_without_an_answer(self):
        self.chat('c1', '2026-09-01', 'How are you? Could you call me?')
        self.chat('c2', '2026-09-10', 'Could you bring the drill on September 20?')
        self.chat('c3', '2026-09-25', 'Can you send the photos before October 1?')
        self.chat('c4', '2026-09-26', 'Will do', mine=True)
        self.build()
        found = self.look()
        self.assertEqual(self.names(found), ['c4', 'c2', 'c1'])
        score = [s for s, _, _ in found['picked']]
        self.assertGreater(score[0], score[2])  # "Will do" counts with what it answers, and a day goes before none
        self.chat('c5', '2026-09-27', 'Great', mine=True)  # one turn is one matter
        self.build()
        self.assertEqual(self.names(), ['c5', 'c2', 'c1'])

    def test_in_a_group_only_what_the_owner_promised_counts(self):
        everybody = ', '.join(f'p{n}@client.example' for n in range(12))
        theirs, mine, later = (handled.email(k, at + 'T08:00:00+00:00', thread='crowd', sent=sent, body=body) for k, at, sent, body in (
            ('theirs', '2026-09-01', False, 'Who can send the minutes?'), ('mine', '2026-09-02', True, 'I will send everybody the minutes of the meeting by September 12.'),
            ('later', '2026-09-03', False, 'Could somebody also book the room?')))
        for e in (theirs, mine, later):
            e['metadata']['cc'] = everybody
        self.store.commit_page('work', None, [theirs, mine, later], record_sync=False, history=True)
        self.chat('g1', '2026-09-05', 'Who brings the cake on October 3?', chat='12@g.us')
        self.chat('g2', '2026-09-06', 'I will bring the cake on October 3', mine=True, chat='12@g.us')
        self.build()
        self.assertEqual(set(self.names()), {'mine', 'g2'})

    def test_it_stops_after_its_rows_and_goes_on_there(self):
        for n in range(9):
            self.mail(f'm{n}', f'2026-09-0{n + 1}', sent=True, body='I will call you on September 20.')
        with mock.patch.object(look_further, 'ROWS', 4):
            found, seen = {'before': None}, []
            for _ in range(5):
                found = self.look(found['before'])
                seen += self.names(found)
                if not found['before']:
                    break
        self.assertEqual(sorted(seen), [f'm{n}' for n in range(9)])
        self.assertEqual(self.look(begin='2030-01-01T00:00:00+00:00', end='2031-01-01T00:00:00+00:00'), {'picked': [], 'rows': 0, 'before': None})

    def test_one_person_or_connection_never_takes_it_all(self):
        picked = [['a', 9, 'loud', [n]] for n in range(50)] + [['a', 5, f'p{n}', [100 + n]] for n in range(50)] + [['b', 1, f'q{n}', [200 + n]] for n in range(50)]
        chosen = look_further.choose(picked, 20, 2)
        self.assertEqual((len(chosen), sum(ids[0] < 50 for _, ids in chosen), sum(c == 'a' for c, _ in chosen)), (20, 5, 12))  # 8 of each, then the best of what is left
        self.assertEqual(len(look_further.choose(picked[:60], 20, 2)), 20)  # the other connection has nothing: its part is for this one, and then for more of the loud one

    def test_a_few_messages_in_each_read_give_the_same_as_all_at_once(self):
        for n in range(23):  # some at the very same moment, where one read ends and the next begins
            self.mail(f'm{n}', f'2026-07-{1 + n // 4:02}', f't{n}')
        with self.store.connect() as db:
            accounts = [r[0] for r in db.execute('SELECT DISTINCT account_id FROM events')]
            begin, end = '2026-07-02', '2026-07-06'
            expected = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='gmail.message' AND occurred_at>=? AND occurred_at<? ORDER BY occurred_at DESC,id DESC", (begin, end))]
            self.assertGreater(len(expected), 9)
            for size in (1, 2, 3, 7, len(expected), 500):
                with mock.patch.object(further_leads, 'PAGE', size):
                    self.assertEqual([r['id'] for r in further_leads.mails(db, 'work', accounts, begin, end)], expected)
                    self.assertEqual(look_further.look(db, accounts[0], 'work', begin, end, None, {'addresses': []}, '2026-09-01')['rows'], len(expected))


class Answers(Base):
    def test_only_what_the_message_says_counts(self):
        self.mail('ask', '2026-09-02', body='Could you send the contract? I need it by September 9.')
        self.mail('old', '2026-02-02', body='Could you send the contract?')
        self.mail('news', '2026-09-20', 'n', body='The contract is off, nobody needs it any more.')
        with self.store.connect() as db:
            talks = [[(dict(e), json.loads(e['metadata']))] for e in db.execute('SELECT * FROM events ORDER BY id')]
        news = talks.pop()[0]
        news[1]['from'] = 'Ann <ann@other.example>'
        one, old = (t[0][0]['id'] for t in talks)
        said = lambda **a: json.dumps({'C1': {'reason': 'asked', 'message': f'E{one}', 'quote': 'Could you send the contract?', 'due': '2026-09-09', 'value': 2, **a}})  # noqa: E731
        good = look_further.answers('Sure: ' + said(), talks, TODAY)
        self.assertEqual(good, [(1, {'reason': 'asked', 'event_id': one, 'quote': 'Could you send the contract', 'due': '2026-09-09', 'value': 2})])
        self.assertEqual(look_further.answers(said(quote='Could you sent the contract?'), talks, TODAY), good)  # a slip: the message's own words
        for bad in ({'quote': 'I need it by September 8.'}, {'quote': ''}, {'reason': 'quiet'}, {'value': 0}, {'value': True}, {'message': 'E999'}):
            self.assertEqual(look_further.answers(said(**bad), talks, TODAY), [], bad)
        for worth, kept in ((2, 0), (3, 1)):  # an ordinary ask grows old, one with much at stake does not
            self.assertEqual(len(look_further.answers(json.dumps({'C2': {'reason': 'asked', 'message': f'E{old}', 'quote': 'Could you send the contract?', 'value': worth}}), talks, TODAY)), kept)
        for reason, due, mine, later in (('intended', '2027-01-01', True, True), ('intended', '2026-10-01', True, False), ('promised', '2026-11-20', False, True),
                                         ('promised', '2026-11-01', True, False), ('promised', '2026-11-20', True, True), ('asked', '2026-12-20', False, False)):
            self.assertEqual('later' in look_further.answers(said(reason=reason, due=due), talks, TODAY, mine=lambda _, m=mine: m)[0][1], later, (reason, due, mine))
        for text, still in (('until the end of December', True), ('before October', True), ('in early March', False), ('may I come?', False), ('soon', False)):
            self.assertEqual(look_further._ahead(text, '2026-02-02T08:00:00+00:00', TODAY), still, text)
        for day, kept in (('2026-12-01', 1), ('2026-03-01', 0)):  # its own day is still to come, or over
            said_old = json.dumps({'C2': {'reason': 'asked', 'message': f'E{old}', 'quote': 'Could you send the contract?', 'value': 2, 'due': day}})
            self.assertEqual(len(look_further.answers(said_old, talks, TODAY)), kept, day)
        changed = said(reason='changed', message=f"E{news[0]['id']}", quote='The contract is off')
        self.assertEqual(look_further.answers(changed, talks, TODAY, beside={1: [news]})[0][1]['with'], [one])  # news elsewhere changes what it stands beside
        self.assertEqual(look_further.answers(changed, talks, TODAY), [])
        self.assertEqual(look_further.answers(said(message=f"E{news[0]['id']}", quote='The contract is off'), talks, TODAY, mine=lambda _: False, beside={1: [news]}), [])  # a matter of its own gets its own turn
        self.assertEqual(look_further.answers(said(quote='Senden Sie den Vertrag'), talks, TODAY)[0][1]['quote'][:8], 'Contract')  # translated: a short message is its own quote
        self.assertEqual(look_further.answers(said(), talks, TODAY, {1}), [])  # somebody asked a whole group
        self.assertEqual(len(look_further.answers(said(reason='promised'), talks, TODAY, {1})), 1)
        self.assertEqual((look_further.answers('{}', talks, TODAY), look_further.answers('no', talks, TODAY)), ([], None))


class Whole(Base):
    """The step by step way, each step as after a restart: nothing is kept in the App itself."""
    def setUp(self):
        super().setUp()
        self.read, self.judged = [], []
        with self.store.connect() as db:
            history.save(db, 'work', {}, '2026-10-19T08:00:00+00:00', 1, '2025-10-01T00:00:00+00:00', True, 365)

    def at(self, stamp):
        handled.HandledFirst.at(self, stamp)

    def app(self, **more):
        app = object.__new__(machine_main.App)
        app.store, app.config = self.store, {'accounts': [handled.GMAIL], 'openclaw_config': '/nowhere'}
        app.look_further_waits, app.history_hold = (lambda: False), (lambda current=None: None)
        app.background_pause = lambda **k: None
        app.finding_reader, app.finding_model = self.reader, self.judge
        return app

    def reader(self, config, text):
        if 'One matter of its owner' in text:  # machine/routines/settled.py, before the judges: tests/test_settled.py
            return '{}'
        self.read.append(text)
        out = {}
        for block in re.split(r'^(?=C\d+\b)', text, flags=re.M)[1:]:
            block = block.split('\nbeside it, ')[0]
            e = re.findall(r'^E(\d+) ', block, re.M)[-1]
            if 'Could you send the contract?' in block:
                out[block.split()[0]] = {'reason': 'asked', 'message': 'E' + e, 'quote': 'Could you send the contract?', 'due': None, 'value': 2}
        return json.dumps(out)

    def judge(self, config, text):
        self.judged.append(text)
        return json.dumps({'open': True, 'value': 3, 'sure': True, 'title': 'Send Sam the contract', 'why': 'Sam asked for it. Nothing was sent since.',
                           'step': 'A late reply.', 'line': 'Sam still waits.', 'right': True})

    def go(self, most=200, begin=dt.datetime(2026, 10, 19, 9, tzinfo=dt.timezone.utc)):
        """Every step until nothing is left, the clock two hours on each time. What they did."""
        did, still = [], 0
        for n in range(most):
            self.at((begin + dt.timedelta(minutes=30 * n)).isoformat())
            with self.store.connect() as db:
                db.execute('UPDATE graph_state SET built_at=?', ((begin + dt.timedelta(minutes=30 * n)).isoformat(),))  # the Graph is built again and again
            word = self.app().look_further_step()
            still = 0 if word else still + 1
            if word:
                did.append(word)
            if still > 6:
                return did
        self.fail(did)

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM suggestions ORDER BY rowid')]

    def test_from_a_year_of_mail_to_three_to_dos_and_then_silence(self):
        for n in range(6):
            self.mail(f'hi{n}', '2026-08-01', f't{n}', sent=True, who=f'p{n}@client{n}.example')
            self.mail(f'ask{n}', f'2026-08-1{n}', f't{n}', who=f'p{n}@client{n}.example')
        self.build()
        did = self.go()
        self.assertEqual((did.count('looked'), did.count('read'), did.count('checked'), did.count('shown')), (4, 1, 6, 3))
        self.assertEqual(len(self.todos()), 3)
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT DISTINCT status FROM deliveries')], ['not_sent'])
            self.assertEqual(db.execute("SELECT count(*) FROM findings WHERE state='waiting'").fetchone()[0], 3)
        self.assertEqual((len(self.read), len(self.judged), self.go()), (1, 12, []))  # the rest waits for the owner, and nothing is read again

    def test_what_has_a_day_soon_is_checked_and_shown_after_its_own_stretch(self):
        for n in range(3):
            self.mail(f'hi{n}', '2026-09-20', f't{n}', sent=True, who=f'p{n}@client{n}.example')
            self.mail(f'ask{n}', f'2026-09-2{n + 1}', f't{n}', who=f'p{n}@client{n}.example')
        self.mail('dated', '2026-09-20', 'd', who='d@client.example', body='Could you send the contract? I need it before October 30.')
        self.mail('far', '2026-09-20', 'f', who='f@far.example', body='Could you send the contract? I need it before December 30.')
        self.mail('old', '2026-03-20', 'o', who='o@old.example', body='Could you send the contract? I need it before October 28.')
        self.build()
        did = self.go()
        self.assertEqual(did[:4], ['looked', 'read', 'checked', 'shown'])
        with self.store.connect() as db:
            shown = [r[0] for r in db.execute("SELECT min(e.source_id) FROM findings f JOIN finding_events x ON x.finding_id=f.id JOIN events e ON e.id=x.event_id WHERE f.state='shown' GROUP BY f.id ORDER BY f.shown_at")]
            self.assertEqual(shown[:2], ['dated', 'old'])  # each right after its stretch; the third place is for the best of the rest
            self.assertEqual((len(shown), findings.soon(db, 'look_further', '2026-10-19T09:00:00+00:00')), (3, []))
            self.assertEqual(len(findings.soon(db, 'look_further', '2026-12-20T09:00:00+00:00')), 1 - ('far' in shown))

    def test_nothing_without_a_day_takes_the_last_place_from_one_with_a_day(self):
        for n, day in enumerate((None, None, '2026-10-25')):
            self.mail(f'm{n}', f'2026-09-2{n}', f't{n}')
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                row = dict(db.execute('SELECT * FROM events WHERE source_id=?', (f'm{n}',)).fetchone())
                fid = look_further.keep(db, 'work', [(row, {})], {'reason': 'asked', 'event_id': row['id'], 'quote': 'Could you send the contract?', 'due': None, 'value': 3}, day)
                findings.looked(db, fid, True, 3 if not day else 1, True, text={'title': 'Send the contract', 'why': 'They asked for it.', 'step': 'A reply.', 'line': 'They wait.'})
        app = self.app()
        with self.store.connect() as db:
            for side in app.finding_sides():
                findings.set_state(db, 'look_further', 'at:' + side, json.dumps({'done': True, 'last': '2026-10-19T08:00:00+00:00', 'known': ['work']}))
        with mock.patch.object(findings, 'room', lambda *a: 1):
            app.look_further_step()
        with self.store.connect() as db:
            self.assertEqual([json.loads(r[0])['day'] for r in db.execute("SELECT text FROM findings WHERE state='shown'")], ['2026-10-25'])

    def test_the_day_is_the_one_asked_for_or_the_next_the_message_names(self):
        e = lambda body, at='2026-09-02': {'kind': 'gmail.message', 'occurred_at': at + 'T08:00:00+00:00', 'title': '', 'body': body, 'metadata': '{}'}  # noqa: E731
        for due, event, day in (('2026-10-20', e('before October 30'), '2026-10-20'), (None, e('before October 30'), '2026-10-30'), (None, e('We met on September 5, answer by November 2'), '2026-11-02'),
                                (None, e('before January 8'), '2027-01-08'), (None, e('before October 1'), None), (None, e('soon'), None), (None, e('on February 30'), None)):
            self.assertEqual(look_further.day_of({'due': due}, event, TODAY), day, event['body'])

    def test_what_the_same_company_wrote_from_another_address_stands_beside_it(self):
        for name, who, day in (('stop', 'team@plantbase.example', '2026-07-01'), ('charged', 'billing@mail.plantbase.example', '2026-09-20'), ('named', 'sam@elsewhere.example', '2026-09-21')):
            self.older(name, day + 'T08:00:00+00:00', name, title='Plantbase', body='Your plan is stopped.' if name == 'stop' else 'Nothing else alike here: Plantbase.', who=who)
        with self.store.connect() as db:
            ids = {n: dict(db.execute('SELECT * FROM events WHERE source_id=?', (n,)).fetchone()) for n in ('stop', 'charged', 'named')}
            self.assertEqual([e['id'] for e, _ in beside.find(db, 'work', ['work'], [ids['stop']], finding_gate.all_of)], [ids['charged']['id'], ids['named']['id']])  # and what somebody says of that company

    def test_a_word_beside_it_is_found_in_its_other_forms_on_a_sealed_machine(self):
        self.mail('ask', '2026-08-11', 't', body='Which electrician should come for the Tarnowski hall?')
        self.mail('there', '2026-08-20', 'u', who='office@sparks.example', body='Our electricians saw the Tarnowski halls today.')
        there = self.event('there')
        self.mail('far', '2026-08-21', 'v', who='news@paper.example', title='The news', body='The election in the city hall is on Sunday.')
        with self.store.connect() as db:
            ask = dict(db.execute("SELECT * FROM events WHERE source_id='ask'").fetchone())
            self.assertEqual([e['id'] for e, _ in beside.find(db, 'work', ['work'], [ask], finding_gate.all_of)], [there])

    def test_a_week_later_it_looks_at_what_came_since_and_at_nothing_twice(self):
        self.mail('hi', '2026-08-01', 't', sent=True)
        self.mail('ask', '2026-08-11', 't')
        self.mail('hi9', '2026-09-20', 't9', sent=True, who='p9@client.example')
        self.mail('new', '2026-10-18', 't9', who='p9@client.example')  # of the reviews' own days still
        self.build()
        self.go()
        self.assertEqual(len(self.read), 1)
        self.at('2026-10-25T09:00:00+00:00')
        self.assertIsNone(self.app().look_further_step())  # six days
        did = []
        for n in range(8):
            self.at(f'2026-10-27T{9 + n:02}:00:00+00:00')
            did.append(self.app().look_further_step())
        self.assertEqual(did[:4], ['looked', 'read', 'checked', 'shown'])
        self.assertEqual(set(did[4:]), {None})
        self.assertEqual(len(self.read), 2)
        self.assertNotIn('2026-08-11', self.read[1].split('\nbeside it')[0])

    def test_what_is_for_later_is_read_again_when_its_time_has_come(self):
        self.mail('hi', '2026-08-01', 't', sent=True)
        self.mail('ask', '2026-08-11', 't')
        self.build()
        reader = self.reader
        self.reader = lambda config, text: reader(config, text).replace('"asked"', '"intended"').replace('null', '"2026-10-25"')
        self.assertEqual((self.go().count('read'), self.judged), (1, []))
        for day, reads in (('2026-10-27', 2), ('2026-11-10', 2)):  # its week, and never after that
            for n in range(8):
                self.at(f'{day}T{9 + n:02}:00:00+00:00')
                self.app().look_further_step()
            self.assertEqual(len(self.read), reads, day)
        self.assertEqual(len(self.todos()), 1)

    def test_an_empty_machine_asks_no_model_and_shows_nothing(self):
        self.assertEqual(set(self.go()), {'looked'})
        self.assertEqual((self.read, self.judged, self.todos()), ([], [], []))

    def test_an_answer_that_never_comes_is_passed_by_after_a_second_try(self):
        self.mail('hi', '2026-08-01', 't', sent=True)
        self.mail('ask', '2026-08-11', 't')
        self.build()
        self.reader = lambda config, text: self.read.append(text) or 'sorry'
        self.assertEqual(self.go().count('read'), 2)
        self.assertEqual(self.todos(), [])

    def test_it_waits_until_a_connection_is_all_here(self):
        with self.store.connect() as db:
            db.execute("UPDATE history_backfill SET done_at=NULL,oldest='2026-08-01T00:00:00+00:00'")
        self.assertEqual(self.go(), ['looked'])  # 30 days are here, 90 are not

    def importing(self, oldest, account='work'):
        with self.store.connect() as db:
            db.execute('UPDATE history_backfill SET done_at=NULL,oldest=? WHERE account_id=?', (oldest, account))

    def test_while_the_import_goes_on_the_first_one_comes_out_of_the_first_month(self):
        for n in range(4):
            self.mail(f'hi{n}', '2026-09-20', f't{n}', sent=True, who=f'p{n}@client{n}.example')
            self.mail(f'ask{n}', f'2026-09-2{n + 1}', f't{n}', who=f'p{n}@client{n}.example')
        self.build()
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO milestones(name,at) VALUES('first_page:work','2026-10-19T08:30:00+00:00')")
        self.importing('2026-09-19T00:00:00+00:00')  # a month is here
        self.assertEqual(self.go(), ['shown'])  # in one go: looked, read, the checks
        self.assertEqual((len(self.todos()), len(self.read), len(self.judged)), (1, 1, 8))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT detail FROM milestones WHERE name='first_finding'").fetchone()[0], '60')
        self.importing('2026-07-01T00:00:00+00:00')  # three months
        self.assertEqual(self.go(), ['shown'])
        with self.store.connect() as db:
            db.execute("UPDATE history_backfill SET done_at='2026-10-19T12:00:00+00:00'")
        self.assertEqual(self.go(), ['looked', 'shown'])  # the last place is kept for one with a day until the whole year is read
        self.assertEqual((len(self.todos()), len(self.read)), (3, 1))

    def test_a_connection_that_comes_later_gets_its_own_look_and_no_other_is_read_again(self):
        self.mail('hi', '2026-08-01', 't', sent=True)
        self.mail('ask', '2026-08-11', 't')
        self.build()
        self.go()
        second = {**handled.GMAIL, 'id': 'second'}
        mail = handled.email('other', '2026-09-22T08:00:00+00:00', thread='o')
        mail['metadata']['from'] = 'Nora <nora@client.example>'
        mine = handled.email('mine', '2026-09-21T08:00:00+00:00', thread='o', sent=True)
        self.store.commit_page('second', None, [{**m, 'account_id': 'second'} for m in (mine, mail)], record_sync=False, history=True)
        self.build()
        with self.store.connect() as db:
            history.save(db, 'second', {}, '2026-10-19T09:00:00+00:00', 1, '2026-09-01T00:00:00+00:00', False, 365)
        one = self.app

        def both():
            app = one()
            app.config['accounts'] = [handled.GMAIL, second]
            return app
        self.app = both
        did = self.go()
        with self.store.connect() as db:
            state = json.loads(findings.state(db, look_further.MAKER, 'at:work'))
        self.assertEqual((state['only'], state['known']), (['second'], ['work', 'second']))
        self.assertEqual((did[0], len(self.read)), ('shown', 2))
        self.assertNotIn('2026-08-11', self.read[-1].split('\nbeside it')[0])

    def test_a_model_that_fails_is_not_asked_again_in_the_same_go(self):
        self.mail('hi', '2026-09-20', 't', sent=True)
        self.mail('ask', '2026-09-22', 't')
        self.build()
        self.importing('2026-09-19T00:00:00+00:00')
        self.reader = lambda config, text: self.read.append(text) or 'sorry'
        self.at('2026-10-19T09:00:00+00:00')
        app = self.app()
        app.look_further_step()
        with self.store.connect() as db:
            db.execute("UPDATE graph_state SET built_at='2026-10-19T09:05:00+00:00'")
        app.look_further_step()
        self.assertEqual(len(self.read), 1)

    def test_a_new_connection_waits_for_the_graph_to_know_its_people(self):
        self.mail('hi', '2026-09-20', 't', sent=True)
        self.mail('ask', '2026-09-22', 't')
        self.build()
        self.importing('2026-09-19T00:00:00+00:00')
        self.at('2026-10-19T09:00:00+00:00')
        with self.store.connect() as db:
            db.execute("UPDATE graph_state SET built_at='2026-10-19T08:00:00+00:00'")
        self.assertEqual([self.app().look_further_step() for _ in range(3)], [None] * 3)
        with self.store.connect() as db:
            db.execute("UPDATE graph_state SET built_at='2026-10-19T09:05:00+00:00'")
        self.assertEqual(self.app().look_further_step(), 'shown')

    def test_the_owners_own_conversations_first_and_their_people_before_the_gate(self):
        """What the owner wrote in is here, the rest of those days is not: read at once, but judged only with all those people sent since."""
        self.mail('hi', '2026-09-20', 't', sent=True)
        self.mail('ask', '2026-09-22', 't')
        self.build()
        self.importing('2026-10-10T00:00:00+00:00')

        def lead(over):
            with self.store.connect() as db:
                db.execute("UPDATE history_backfill SET state=?", (json.dumps({'lead': {'begin': '2026-09-19T09:00:00+00:00', 'over': over}}),))

        def built(at):
            with self.store.connect() as db:
                db.execute('UPDATE graph_state SET built_at=?', (at,))
        self.at('2026-10-19T09:00:00+00:00')
        lead(False)
        self.assertIsNone(self.app().look_further_step())  # not in yet
        lead(True)
        self.assertIsNone(self.app().look_further_step())  # the Graph doesn't know them yet
        built('2026-10-19T09:05:00+00:00')
        self.at('2026-10-19T09:10:00+00:00')
        self.assertEqual(self.app().look_further_step(), 'read')
        self.assertEqual((len(self.read), self.judged), (1, []))
        with self.store.connect() as db:
            self.assertEqual(json.loads(findings.state(db, look_further.MAKER, 'wants:work'))['people'], ['sam@client.example'])
        built('2026-10-19T09:15:00+00:00')
        self.assertIsNone(self.app().look_further_step())  # their mails were not read yet
        with self.store.connect() as db:
            findings.set_state(db, look_further.MAKER, 'wants:work', None)
        self.at('2026-10-19T09:20:00+00:00')
        self.assertIsNone(self.app().look_further_step())  # and now the Graph has to know those
        built('2026-10-19T09:25:00+00:00')
        self.assertEqual(self.app().look_further_step(), 'shown')
        self.importing('2026-09-18T00:00:00+00:00')  # all of those days: nothing is read twice
        built('2026-10-19T09:45:00+00:00')
        self.at('2026-10-19T09:40:00+00:00')
        for _ in range(4):
            self.app().look_further_step()
        self.assertEqual(len(self.read), 1)

    def test_a_whole_stretch_gives_it_its_turn_at_once(self):
        self.at('2026-10-19T09:00:00+00:00')
        for before, after, done, due in ((None, '2026-10-01', False, False), ('2026-10-01', '2026-09-18', False, True), ('2026-09-18', '2026-09-01', False, False), ('2026-09-01', None, True, True)):
            app = self.app()
            app.look_further_came(before, after, done)
            self.assertIs(app.__dict__.get('_look_further_due', False), due, after)

    def test_the_month_that_was_read_early_is_used_at_once(self):
        with self.store.connect() as db:
            self.assertFalse(look_back.whole(db, 'work', '2026-09-20T09:00:00+00:00'))
            db.execute("INSERT OR REPLACE INTO milestones(name,at) VALUES('first_page:work','2026-10-19T08:30:00+00:00')")
            for detail, whole in (('{"ids":[],"again":true}', False), ('{"ids":[]}', True)):
                db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (look_back.MARK, '2026-10-19T08:40:00+00:00', detail))
                self.assertIs(look_back.whole(db, 'work', '2026-09-19T09:00:00+00:00'), whole)
            self.assertFalse(look_back.whole(db, 'work', '2026-07-21T09:00:00+00:00'))
            self.assertFalse(look_back.whole(db, 'later', '2026-09-20T09:00:00+00:00'))

    def test_a_state_from_before_this_reads_nobody_again(self):
        self.mail('hi', '2026-08-01', 't', sent=True)
        self.mail('ask', '2026-08-11', 't')
        self.build()
        self.go()
        with self.store.connect() as db:
            state = json.loads(findings.state(db, look_further.MAKER, 'at:work'))
            findings.set_state(db, look_further.MAKER, 'at:work', json.dumps({k: v for k, v in state.items() if k != 'known'}))
        self.assertEqual(self.go(), [])

    def test_a_mailbox_too_full_for_one_month_is_checked_and_shown_first_and_read_on_in_the_next(self):
        for n, (one, two) in enumerate((('2026-09-20', '2026-09-22'), ('2026-08-01', '2026-08-11'))):
            self.mail(f'hi{n}', one, f't{n}', sent=True, who=f'p{n}@client{n}.example')
            self.mail(f'ask{n}', two, f't{n}', who=f'p{n}@client{n}.example')
        self.build()
        with mock.patch.object(findings, '_purse', lambda config: 2.0), mock.patch.object(findings, 'left', lambda db, config: 0.8 if self.read else 2.0):
            did = self.go()
        self.assertEqual((did.count('read'), did.count('checked'), did.count('shown')), (1, 1, 1))  # the newest is out, and the rest waits
        with self.store.connect() as db:
            state = json.loads(findings.state(db, 'look_further', 'at:work'))
            self.assertEqual((state['days'], len(state['read']), state['short'], state.get('done')), (180, 1, True, None))  # the 90 days' one, the next stretch already named
        did = self.go(begin=dt.datetime(2026, 11, 2, 9, tzinfo=dt.timezone.utc))  # the month after
        self.assertEqual((did.count('read'), did.count('checked'), did.count('shown')), (1, 1, 1))

    def test_the_newest_days_of_both_areas_go_before_the_older_ones_of_either(self):
        app, turns = self.app(), []
        app.finding_sides = lambda: {'work': [], 'personal': []}
        app.look_further_side = turns.append
        for work, personal, order in ((90, 30, ['personal', 'work']), (90, 90, ['work', 'personal']), (30, 365, ['work', 'personal'])):
            with self.store.connect() as db:
                for side, days in (('work', work), ('personal', personal)):
                    findings.set_state(db, 'look_further', 'at:' + side, json.dumps({'days': days}))
            turns.clear()
            app.look_further_turn()
            self.assertEqual(turns, order)

    def test_an_empty_purse_asks_nobody_and_loses_nothing(self):
        self.mail('hi', '2026-08-01', 't', sent=True)
        self.mail('ask', '2026-08-11', 't')
        self.build()
        with mock.patch.object(findings, 'left', lambda db, config: 0.0):
            for _ in range(20):
                self.app().look_further_step()
            self.go_on = self.read
        self.assertEqual(self.read, [])
        self.assertEqual(self.go().count('shown'), 1)


if __name__ == '__main__':
    unittest.main()
