"""`assistant learn older` (machine/learning/learn_older.py, machine/app/learn_older.py): more of the owner's own older messages, read once and
only when asked: which ones and in what order, never one twice (also after a restart, Stop or Undo), private life never on Work, everything it
kept removable in one go, and a report without a word of anyone's. Made-up people and messages; no model and no network."""
import contextlib
import datetime as dt
import io
import json
import re
import unittest
from unittest.mock import patch

import test_history_notes_channels as base
import cli
from machine import actions as machine_actions
from machine.app.ask_owner import came_from
from machine.learning import history_notes, learn_older
from machine.learning import loop as learning_loop
from machine.store import history as history_store
from machine.store.facts import fact_line

NOW, ME = base.NOW, base.ME
ACCOUNTS = [*base.ACCOUNTS, {'id': 'home', 'service': 'gmail', 'boundary': 'personal', 'email': ME}, {'id': 'team', 'service': 'gmail', 'boundary': 'work:acme', 'email': ME}]
WALTER, GROUP = '32470000001@s.whatsapp.net', '3247-99@g.us'
FILLER = ('amber', 'basil', 'cedar', 'delta', 'ember', 'fjord', 'grove', 'heron', 'inlet', 'jetty')


class Refused(Exception):
    reason = 'plan_limit'


class LearnOlder(unittest.TestCase):
    event, model, facts = base.Channels.event, base.Channels.model, base.Channels.facts  # its helpers, not its tests

    def setUp(self):
        base.Channels.setUp(self)
        self.store.accounts = ACCOUNTS
        self.accounts = ACCOUNTS
        with self.store.connect() as db:  # who they chat with is in the Graph: a note told to nobody it knows is not kept
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','Walter Client',1,0,'{}')", ('wa:' + WALTER.split('@')[0],))
            db.execute('DELETE FROM graph_nodes WHERE id=?', (base.WALTER,))
        self.app = self.new_app(self.model([]))

    def new_app(self, model):
        app = object.__new__(base.a.App)
        app.store, app.config = self.store, {**base.CONFIG, 'accounts': self.accounts}
        app.limit_fallback = lambda: None
        app.background_pause = lambda job=None, **k: None
        app.background_spaced = lambda: True
        app.background_started = lambda: None
        app.owner_emails = lambda: {ME}
        app.history_notes_model = model
        return app

    def wa(self, days, body, chat=WALTER, mine=True, account='wa'):
        name = 'Family' if chat == GROUP else 'Walter Client'
        return self.event(account, 'whatsapp.message', days, body, {'chat_name': name, 'chat_id': chat, 'from_me': mine, 'display_text': False}, history=True)

    def mail(self, account, days, body):
        return self.event(account, 'gmail.message', days, body, {'from': f'Sam <{ME}>', 'to': 'Ann <ann@friend.example>', 'labels': ['SENT']}, history=True, title='Hello')

    def line(self, n):
        return f'Note {n}: the {FILLER[n % 10]} {FILLER[n // 10 % 10]} walk near the {FILLER[n // 100 % 10]} house again'

    def ran(self, *accounts, sample=()):
        """These connections had their first pass, now; it took `sample` (all when nothing says otherwise)."""
        with self.store.connect() as db:
            for account in accounts:
                history_store.save(db, account, {}, NOW.isoformat(), 10, NOW.isoformat(), True, 365)
                history_notes.mark_read(db, [account], {'read': 1, 'cursor': history_notes.arrived(db, [account])})
                db.execute("UPDATE learning_state SET value=json_set(value,'$.at',?) WHERE key=?", (NOW.isoformat(), history_notes.RUN + ':' + account))
        taken = set(sample)
        started = patch.object(history_notes, 'richest', lambda rows, shares=True: [r for r in rows if r['id'] in taken])
        started.start()
        self.addCleanup(started.stop)

    def do(self, step, **args):
        return self.app.action('learn_older', {'do': step, **args})

    def passes(self, most=20):
        """The service's steps, some time apart, until nothing starts any more."""
        for n in range(most):
            self.clock[0] += dt.timedelta(hours=4)
            if not self.app.learn_older_step({}):
                return n
            self.app.history_notes_thread.join(20)
        return most

    @staticmethod
    def shown(seen):
        return [int(i) for p in seen if p.startswith('Below are older messages') for i in re.findall(r'^H(\d+) \|', p, re.M)]

    def test_only_unread_messages_they_sent_in_the_order_people_close_come_first(self):
        work = [self.mail('team', 3, self.line(1))]
        group = [self.wa(4, self.line(2), GROUP)]
        mail = [self.mail('home', 5, self.line(3))]
        old, new = self.wa(90, self.line(4)), self.wa(9, self.line(5))
        tg = self.event('tg', 'telegram.message', 30, self.line(6), {'chat_name': 'Ann', 'chat_id': '77', 'chat_kind': 'private', 'from_me': True, 'forwarded': False}, history=True)
        read = self.wa(8, self.line(7))
        self.wa(7, self.line(8), mine=False)  # someone else's
        self.wa(6, 'Yes that is fine')  # under six words
        self.wa(95, self.line(5))  # said before
        unread = self.event('sig', 'signal.message', 2, self.line(9), {'chat_name': 'Ann', 'chat_id': '78', 'from_me': True}, history=True)  # no first pass yet: that one reads it
        self.ran('wa', 'tg', 'home', 'team', sample=[read])
        self.clock[0] += dt.timedelta(hours=1)
        after = self.wa(1, self.line(10))  # came in since: a later pass reads it
        chosen, order = learn_older.choose(self.store, ACCOUNTS, {ME}, 100, pause=lambda s: None)
        self.assertEqual(chosen, [new, tg, old] + mail + group + work)
        self.assertEqual((order['order'], order['chats']), ({'one_to_one': 3, 'mail': 1, 'groups': 1, 'work': 1}, 5))
        self.assertFalse({read, unread, after} & set(chosen))
        self.assertEqual(learn_older.choose(self.store, ACCOUNTS, {ME}, 2, pause=lambda s: None)[0], [new, tg])  # one of each chat before a second

    def test_one_chatty_contact_never_takes_the_place_of_the_quiet_ones(self):
        def said(n):
            return f'Number {n} is what I told you about {FILLER[n % 10]} {FILLER[n // 10 % 10]} and {FILLER[n // 100 % 10]} things'
        chatty = [self.wa(1 + n, said(n)) for n in range(400)]  # one a day, for over a year
        rich = self.wa(150, 'We drink gin tonic with cucumber at Lake Como in 2024 because the lemon gives me a rash on both of my arms every summer')
        quiet = {}
        for person in range(30):
            for n in range(3):
                quiet[self.wa(500 + 40 * person + 200 * n, said(1000 + 10 * person + n), f'3248000{person:04}@s.whatsapp.net')] = person
        group = {self.wa(20 + n, said(2000 + n), GROUP) for n in range(60)}
        mail = {self.mail('home', 20 + n, said(3000 + n)) for n in range(5)}
        work = {self.mail('team', 20 + n, said(4000 + n)) for n in range(60)}
        self.ran('wa', 'home', 'team')
        chosen, spread = learn_older.choose(self.store, ACCOUNTS, {ME}, 200, pause=lambda s: None)
        self.assertEqual((len(chosen), len(set(chosen))), (200, 200))
        self.assertTrue(set(quiet) <= set(chosen))  # all of the 30, all they have
        self.assertEqual({'groups': len(group & set(chosen)), 'mail': len(mail & set(chosen)), 'work': len(work & set(chosen))}, {'groups': 20, 'mail': 5, 'work': 30})
        self.assertEqual(spread['order'], {'one_to_one': 145, 'mail': 5, 'groups': 20, 'work': 30})  # what mail lacks went to one-to-one
        self.assertEqual((spread['chats'], sum(spread['years'].values())), (34, 200))
        self.assertGreater(len(spread['years']), 3)
        mine = [chatty.index(i) for i in chosen if i in set(chatty)]
        self.assertEqual(len(mine) + (rich in chosen), 55)  # over 40 only since the quiet ones ran out
        thirds = [sum(low <= n < low + 133 for n in mine) for low in (0, 133, 266)]
        self.assertTrue(all(n >= 15 for n in thirds), thirds)
        self.assertIn(rich, chosen)
        few, _ = learn_older.choose(self.store, ACCOUNTS, {ME}, 50, pause=lambda s: None)
        self.assertEqual(len({quiet[i] for i in few if i in quiet}), 30)
        self.assertLessEqual(len(set(few) & set(chatty)), 2)

    def test_nothing_starts_by_itself_and_only_the_command_may(self):
        self.wa(9, self.line(1))
        self.ran('wa')
        self.assertFalse(self.app.learn_older_step({}))
        self.assertEqual(self.do('status')['older']['state'], 'never')
        self.assertNotIn('learn_older', machine_actions.DASHBOARD_ACTIONS)
        for wrong in (0, 1001, '5', None, True):
            with self.assertRaises(ValueError):
                self.do('start', messages=wrong)

    def test_each_is_read_once_also_after_a_restart_a_stop_and_a_second_time(self):
        ids = {self.wa(10 + n, self.line(n)) for n in range(330)}
        self.ran('wa')
        seen = []
        self.app = self.new_app(self.model([], seen=seen))
        self.do('start', messages=300)
        with self.assertRaises(ValueError):
            self.do('start', messages=300)  # running already
        self.clock[0] += dt.timedelta(hours=4)
        self.assertTrue(self.app.learn_older_step({}))
        self.app.history_notes_thread.join(20)
        self.assertEqual((len(self.shown(seen)), self.do('status')['older']['read']), (learn_older.PASS, learn_older.PASS))
        self.assertFalse(self.app.learn_older_step({}))  # its pace: not at once again
        self.app = self.new_app(self.model([], seen=seen))  # the service started again
        self.passes()
        said = self.do('status')['older']
        self.assertEqual((said['state'], said['why'], said['read'], said['left'], len(self.shown(seen))), ('done', 'all_read', 300, 0, 300))
        self.do('start', messages=100)
        self.passes()
        self.assertEqual((len(self.shown(seen)), set(self.shown(seen))), (330, ids))
        self.do('undo')
        self.do('start', messages=100)
        self.passes()
        self.assertEqual(len(self.shown(seen)), 330)
        self.assertEqual(self.do('status')['older']['why'], 'all_read')

    def test_a_message_deleted_or_edited_after_it_was_chosen_is_left_out(self):
        ids = [self.wa(10 + n, self.line(n)) for n in range(6)]
        self.ran('wa')
        self.do('start', messages=6)
        seen, choose = [], learn_older.choose

        def then_gone(*a, **k):
            found = choose(*a, **k)
            with self.store.connect() as db:
                db.execute('UPDATE events SET deleted=1 WHERE id=?', (ids[0],))
                db.execute('UPDATE events SET ingested_at=? WHERE id=?', ((self.clock[0] + dt.timedelta(minutes=1)).isoformat(), ids[1]))
            return found
        self.app = self.new_app(self.model([], seen=seen))
        with patch.object(learn_older, 'choose', then_gone):
            self.passes()
        self.assertEqual(set(self.shown(seen)), set(ids[2:]))
        self.assertEqual(self.do('status')['older']['read'], 4)

    LIFE = [('My sister Lena lives in Ghent with her two kids', 'Your sister Lena lives in Ghent with her two kids.', 'family', 'fact', 'personal'),
            ('I always drink my coffee black without any sugar', 'You always drink your coffee black without any sugar.', 'tastes', 'preference', 'work'),
            ('I always go running on Tuesday evenings after dinner', 'You always go running on Tuesday evenings after dinner.', 'habits', 'fact', 'work'),
            ('We always invoice clients on the first working day', 'You always invoice clients on the first working day.', 'work', 'fact', 'work')]

    def life(self):
        """Four facts said in one-to-one personal chats, as a model gives them: the tastes and habits wrongly called work."""
        ids = [self.wa(20 + n, said + '.') for n, (said, *_) in enumerate(self.LIFE)]
        return ids, [{'kind': kind, 'text': text, 'quote': said, 'topic': topic, 'area': area, 'is_about': 'owner'} for said, text, topic, kind, area in self.LIFE]

    def test_private_life_never_lands_on_work_and_how_do_you_know_names_the_message(self):
        ids, items = self.life()
        self.ran('wa')
        self.app = self.new_app(self.model(items))
        self.do('start', messages=10)
        self.passes()
        kept = {f['quote']: f for f in self.facts()}
        self.assertEqual(len(kept), 4, self.do('status'))
        self.assertEqual({q: f['side'] for q, f in kept.items()}, {said: 'work' if topic == 'work' else 'personal' for said, _, topic, _, _ in self.LIFE})
        for event, (said, *_) in zip(ids, self.LIFE):
            self.assertEqual((kept[said]['source'], kept[said]['decision_id'].rsplit(':', 1)[-1]), ('history:whatsapp', str(event)))
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM facts')]
            self.assertTrue(all('WhatsApp message' in str(v) for v in came_from(db, rows).values()))
        said = self.do('status')['older']
        self.assertEqual((said['kept'], said['kinds']), (4, {'tastes': 1, 'habits': 1, 'health': 0, 'family': 1, 'work': 1, 'other': 0}))
        for secret in ('Lena', 'Ghent', 'coffee', 'Walter', WALTER):
            self.assertNotIn(secret, json.dumps(said))

    def said(self, days, body, text, lasts, topic='other', **more):
        """One message of theirs, and the note a model gives of it."""
        self.wa(days, body + '.')
        return {'kind': 'fact', 'text': text, 'quote': body, 'topic': topic, 'area': 'personal', 'is_about': 'owner', 'lasts': lasts, **more}

    def learned(self, items, review=None):
        self.ran('wa')
        self.app = self.new_app(self.model([{k: v for k, v in i.items() if v is not None or k == 'lasts'} for i in items], review=review))
        self.do('start', messages=50)
        self.passes()
        return [f['text'] for f in self.facts()]

    def test_what_can_change_is_kept_as_said_then_and_a_passing_state_not_at_all(self):
        old = 10 * 365
        found = self.learned([
            self.said(old, 'I live in Ghent near the big old harbor', 'You live in Ghent near the big old harbor.', 'can change', then='You lived in Ghent near the big old harbor.'),
            self.said(old + 1, 'I never drink any coffee at all these days', 'You never drink any coffee.', None, then='You never drank any coffee.'),  # it didn't say: as what can change
            self.said(old + 2, 'My boss Tom approves every single holiday request', 'Your boss Tom approves every single holiday request.', 'can change', then='Your boss Tom approved every single holiday request.'),
            self.said(old + 5, 'I run a small bakery together with my cousin', 'You run a small bakery together with your cousin.', 'can change'),  # no past tense given
            self.said(old + 6, 'I park the car behind the old station building', 'You park the car behind the old station building.', 'can change', then='You parked the car in Bruges.'),
            self.said(old + 3, 'We are expecting our second baby around Easter', 'You are expecting your second baby around Easter.', 'passing'),
            self.said(old + 4, 'I have always hated olives since I was a kid', 'You have always hated olives since you were a kid.', 'lasting'),
            self.said(30, 'I go swimming in the outdoor pool on Mondays', 'You go swimming in the outdoor pool on Mondays.', 'can change')])
        self.assertEqual(set(found), {'In December 2016 you lived in Ghent near the big old harbor; that may have changed since.', 'In December 2016 you never drank any coffee; that may have changed since.',
                                      'In December 2016 your boss Tom approved every single holiday request; that may have changed since.', 'You have always hated olives since you were a kid.',
                                      'You go swimming in the outdoor pool on Mondays.'})
        self.assertEqual(self.do('status')['older']['not_kept'], {'passing': 1, 'may_have_changed': 2})
        with self.store.connect() as db:  # what drafts, reviews and Ask get of it: its own text, so the day is always with it
            lines = [fact_line(dict(r)) for r in db.execute('SELECT * FROM facts')]
        self.assertTrue(all('that may have changed since' in line for line in lines if re.search('Ghent|coffee|boss', line)), lines)

    def checked(self, answers):
        """The model's check, which says more of the notes that have these words: {words: {key: value}}."""
        ask = self.app.history_notes_model

        def reply(prompt, thinking=None):
            answer = json.loads(ask(prompt, thinking))
            if prompt.startswith('Each note below was made'):
                for n, text in re.findall(r'^N(\d+)\. (.*)$', prompt, re.M):
                    for words, more in answers.items():
                        if words in text:
                            answer['N' + n].update(more)
            return json.dumps(answer)
        self.app.history_notes_model = reply

    def test_what_was_over_is_plainly_past_and_what_served_only_its_moment_goes(self):
        items = [self.said(400, 'I worked for the Hart bakery from 2009 to 2014', 'You worked for the Hart bakery from 2009 to 2014.', 'over'),
                 self.said(401, 'I once broke my collarbone on the ski slopes', 'You once broke your collarbone on the ski slopes.', 'over'),
                 self.said(402, 'I am the treasurer of the village brass band', 'You are the treasurer of the village brass band.', 'can change', then='You were the treasurer of the village brass band.'),
                 self.said(403, 'I rented a studio above the flower market', 'You rented a studio above the flower market.', 'over'),
                 self.said(404, 'Walter should send a photo of the broken lamp', 'Walter should send a photo of the broken lamp.', 'lasting')]
        self.ran('wa')
        self.app = self.new_app(self.model(items))
        self.checked({'treasurer': {'time': 'over'}, 'studio': {'time': 'open'}, 'lamp': {'worth': False}, 'bakery': {'worth': True, 'time': 'over'}})
        self.do('start', messages=50)
        self.passes()
        month = lambda days: f'{NOW - dt.timedelta(days=days):%B %Y}'
        self.assertEqual({f['text'] for f in self.facts()}, {
            'You worked for the Hart bakery from 2009 to 2014.', f'You once broke your collarbone on the ski slopes (said in {month(401)}).',
            f'You were the treasurer of the village brass band (said in {month(402)}).', f'In {month(403)} you rented a studio above the flower market; that may have changed since.'})
        self.assertEqual(self.do('status')['older']['not_kept'], {'not_worth': 1})

    def test_what_can_not_change_is_said_plainly(self):
        items = [self.said(900, 'We got married on the 14th of June and it rained', 'You got married on the 14th of June.', 'lasting'),
                 self.said(901, 'We moved to the old mill in 2012 with the cats', 'You moved to the old mill in 2012.', 'can change', then='You moved to the old mill in 2012.'),
                 self.said(902, 'I live in Ghent near the big old harbor', 'You live in Ghent near the big old harbor.', 'can change', then='You lived in Ghent near the big old harbor.'),
                 self.said(903, 'I worked for the Hart bakery when I was young', 'You worked for the Hart bakery when you were young.', 'over'),
                 self.said(904, 'I tore my Achilles tendon in 2014 while skiing', 'You tore your Achilles tendon in 2014 while skiing.', 'over')]
        self.ran('wa')
        self.app = self.new_app(self.model(items))
        self.checked({'married': {'time': 'open'}, 'mill': {'time': 'open'}, 'harbor': {'time': 'always'}, 'Hart': {'time': 'always'}, 'Achilles': {'time': 'open'}})
        self.do('start', messages=50)
        self.passes()
        month = lambda days: f'{NOW - dt.timedelta(days=days):%B %Y}'
        self.assertEqual({f['text'] for f in self.facts()}, {
            'You got married on the 14th of June.', 'You moved to the old mill in 2012.', 'You tore your Achilles tendon in 2014 while skiing.', f'You worked for the Hart bakery when you were young (said in {month(903)}).',
            f'In {month(902)} you lived in Ghent near the big old harbor; that may have changed since.'})

    def test_one_kept_with_the_old_ending_still_gives_way_to_a_newer_message(self):
        self.now_says('In March 2023 you lived at Birch Lane 14 in Ghent; unknown whether that is still so.', '2023-03-01')
        days, body, text, then = self.HOMES[-1]
        found = self.learned([self.said(days, body, text, 'can change', then=then)], review=self.all_homes)
        self.assertEqual(found, [f'In {NOW - dt.timedelta(days=days):%B %Y} your home address was Birch Lane 14 in Ghent; that may have changed since.'])

    def test_what_is_of_no_use_goes_from_new_messages_too(self):
        items = [self.said(3, 'I do most of my work on a computer', 'You do most of your work on a computer.', None),
                 self.said(4, 'I never plan any visits on Friday afternoons', 'You never plan any visits on Friday afternoons.', None)]
        seen = []
        self.app = self.new_app(self.model([{k: v for k, v in i.items() if v is not None} for i in items], seen))
        self.checked({'computer': {'use': 'nothing', 'worth': False}, 'Friday': {'use': 'plan visits on another day', 'worth': False}})  # a use it names itself counts
        found = history_notes.run(self.store, ACCOUNTS, ['wa'], {ME}, 'December 10, 2026', self.app.history_notes_model)
        self.assertEqual(([f['text'] for f in self.facts()], found['dropped']), (['You never plan any visits on Friday afternoons.'], {'not_worth': 1}))
        self.assertEqual([a['why'] for a in found['set_aside']], ['not_worth'])
        self.assertTrue(any('"use"' in prompt for prompt in seen))

    HOMES = ((900, 'We live at Birch Lane 14, ring at the green door', 'You live at Birch Lane 14, with the green door.', 'You lived at Birch Lane 14, with the green door.'),
             (700, 'Send it to our place, Birch Lane 14 next to the baker', 'Your home is at Birch Lane 14, next to the baker.', 'Your home was at Birch Lane 14, next to the baker.'),
             (300, 'Our home address is Birch Lane 14 in Ghent', 'Your home address is Birch Lane 14 in Ghent.', 'Your home address was Birch Lane 14 in Ghent.'))

    def one_by_one(self, items, review):
        """A pass for each message, the oldest first."""
        def oldest_first(store, *_, **__):
            with store.connect() as db:
                return [r[0] for r in db.execute('SELECT id FROM events ORDER BY occurred_at')], {}
        with patch.object(learn_older, 'PASS', 1), patch.object(learn_older, 'choose', oldest_first):
            return self.learned(items, review=review)

    @staticmethod
    def all_homes(prompt):
        """The review: every note on that address is one matter, the newest first."""
        found = re.findall(r'^N(\d+) \([^\n]*?(\d{4}-\d\d-\d\d)\): <<<[^\n]*Birch', prompt, re.M)
        return {'same': [['N' + n for n, _ in sorted(found, key=lambda f: f[1], reverse=True)]]}

    def test_one_matter_said_in_many_messages_is_one_note_the_newest(self):
        self.one_by_one([self.said(days, body, text, 'can change', then=then) for days, body, text, then in self.HOMES], self.all_homes)  # the one on Learning gives way
        month = f'{NOW - dt.timedelta(days=300):%B %Y}'
        want = [f'In {month} your home address was Birch Lane 14 in Ghent; that may have changed since.']
        self.assertEqual([f['text'] for f in self.facts()], want)
        self.do('undo')
        self.assertEqual(self.facts(), [])

    def test_a_newer_one_said_at_work_ends_the_older_one_said_at_home(self):
        accountant = lambda days, year, **more: self.said(days, f'Greet Maes does our books since {year} or so', f'Greet Maes does your books since {year}.', 'can change',
                                                          then=f'Greet Maes did your books since {year}.', **more)
        same = lambda prompt: {'same': [['N1', 'N2']]} if 'N2 (' in prompt else {}
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET info='{\"side\":\"work\"}'")
        found = self.one_by_one([accountant(900, 2011), accountant(300, 2012, topic='work', area='work')], same)
        self.assertEqual([('2012' in text, text.count('Greet')) for text in found], [(True, 1)])
        self.assertEqual(self.facts()[0]['side'], 'work')

    def test_and_so_it_is_within_one_pass(self):
        found = self.learned([self.said(days, body, text, 'can change', then=then) for days, body, text, then in self.HOMES], review=self.all_homes)
        self.assertEqual(len(found), 1)
        self.assertIn('your home address was Birch Lane 14 in Ghent', found[0])
        with self.store.connect() as db:  # it rests on all three messages
            evidence = json.loads(db.execute("SELECT value FROM learning_state WHERE key LIKE 'fact_evidence%' OR key LIKE ?", (learn_older.EVIDENCE + ':%',)).fetchone()[0])
        self.assertEqual(len(evidence), 3)

    def test_what_is_over_keeps_its_own_words_beside_what_may_still_be_so(self):
        both = 'I ran the Hart bakery until 2018, so I know how flour prices work'
        over = self.said(900, both, 'You ran the Hart bakery until 2018.', 'over')
        over['quote'] = 'I ran the Hart bakery until 2018'
        knows = {**over, 'text': 'You know how flour prices work.', 'quote': both, 'lasts': 'can change', 'then': 'You knew how flour prices worked.'}
        found = self.learned([over, knows], review=lambda prompt: {'rules': [{'text': 'You ran the Hart bakery until 2018, so you know how flour prices work.', 'from': ['N1', 'N2']}]})
        self.assertIn('You ran the Hart bakery until 2018.', found)
        self.assertEqual(len(found), 2)

    def test_what_learning_says_of_now_stays_when_an_older_message_says_it_again(self):
        self.now_says('You live at Birch Lane 14 in Ghent.', '2025-01-01')  # before the newest of them
        found = self.learned([self.said(days, body, text, 'can change', then=then) for days, body, text, then in self.HOMES], review=self.all_homes)
        self.assertEqual(found, ['You live at Birch Lane 14 in Ghent.'])

    def test_a_same_that_makes_no_sense_changes_nothing(self):
        notes = [{'text': 'You live at Birch Lane 14.', 'quote': 'x', 'at': '2024-01-01T10:00:00+00:00', 'area': 'work', 'event_id': 1, 'about': ''},
                 {'text': 'Your sister repairs violins.', 'quote': 'y', 'at': '2025-01-01T10:00:00+00:00', 'area': 'work', 'event_id': 2, 'about': ''},
                 {'text': 'Your home is Birch Lane 14.', 'quote': 'z', 'at': '2025-01-01T10:00:00+00:00', 'area': 'work', 'event_id': 3, 'about': 'Ann', 'scope': 'with:ann'}]
        for same in (None, 'N1', [3], [['N1']], [['N1', 'N9']], [['N1', 'N2']], [['N1', 'N3']], [[None, {}]]):
            self.assertEqual(history_notes.one_matter([dict(n) for n in notes], 3, same, set()), (set(), []), same)

    def now_says(self, text, day='2026-11-20'):
        """A fact Learning has already, said lately."""
        with self.store.connect() as db:
            return db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source,side,scope) VALUES(?,'d9',?,'fact','fact','owner','personal','area')",
                              (text, day + 'T10:00:00+00:00')).lastrowid

    def test_a_newer_fact_wins_and_an_older_message_never_ends_it(self):
        self.now_says('You live in Antwerp.')
        item = self.said(3650, 'I live in Ghent near the big old harbor', 'You live in Ghent near the big old harbor.', 'can change', then='You lived in Ghent near the big old harbor.')
        for review in ({'ended': ['N1']}, {'ended': ['N2'], 'by': {'N2': 'N1'}}):
            with self.subTest(review=review):
                found = self.learned([item], review=lambda prompt, review=review: review)
                self.assertIn('You live in Antwerp.', found)
                if review['ended'] == ['N1']:
                    self.assertEqual(found, ['You live in Antwerp.'])
                    self.wa(3649, 'I live in Ghent near the big old harbor, you know.')  # once more, for the second answer
                    with self.store.connect() as db:
                        db.execute("DELETE FROM learning_state WHERE key=?", (learn_older.STATE,))

    def test_an_old_message_read_today_is_not_newer_for_the_learning_loop_either(self):
        now_true = self.now_says('You live in Antwerp.')
        found = self.learned([self.said(3650, 'I live in Ghent near the big old harbor', 'You live in Ghent near the big old harbor.', 'can change', then='You lived in Ghent near the big old harbor.')])
        self.assertEqual(len(found), 2)
        with self.store.connect() as db:
            old = db.execute("SELECT id FROM facts WHERE text LIKE '%Ghent%'").fetchone()[0]
            self.assertIsNone(learning_loop.outdated_of(db, {'target': now_true, 'by': old}, ()))
            self.assertEqual(learning_loop.outdated_of(db, {'target': old, 'by': now_true}, ())[1:], ('contradicted', now_true))

    def test_a_topic_given_as_the_kind_costs_no_pass(self):
        ids, items = self.life()
        self.ran('wa')
        self.app = self.new_app(self.model([dict(items[2], kind='habit'), dict(items[1], kind='taste')]))
        self.do('start', messages=10)
        self.passes()
        said = self.do('status')['older']
        self.assertEqual((said['read'], said['kinds']['habits'], said['kinds']['tastes']), (4, 1, 1))

    def test_answers_that_cannot_be_read_end_it_after_three(self):
        self.wa(10, self.line(1))
        self.ran('wa')
        asked = []
        self.app = self.new_app(lambda prompt, thinking=None: asked.append(prompt) or 'no list')
        self.do('start', messages=10)
        self.passes()
        said = self.do('status')['older']
        self.assertEqual((said['state'], said['why'], said['read'], said['passes'], len(asked)), ('stopped', 'failed', 0, 0, learn_older.TRIES))

    def test_health_and_family_are_personal_wherever_they_were_said(self):
        for home, topic, area, want in (('work', 'family', 'work', 'personal'), ('work', 'health', 'work', 'personal'), ('work', 'habits', 'work', 'work'),
                                        ('personal', 'work', 'work', 'work'), ('personal', 'nonsense', 'work', 'personal'), ('personal', None, None, 'personal')):
            item = {'topic': topic, 'area': area}
            history_notes.topic_area(item, home)
            self.assertEqual(item['area'], want, (home, topic))

    def test_the_ordinary_pass_has_its_own_test_of_worth_and_the_same_guard_of_private_life(self):
        for topics in (False, True):
            self.assertIn('"topic"', str(history_notes.extract_prompt('today', 'x', topics=topics)))
        ids, items = self.life()
        seen = []
        found = history_notes.run(self.store, ACCOUNTS, ['wa'], {ME}, 'December 10, 2026', self.model(items, seen))
        self.assertEqual(len(seen), 3)
        for older in (history_notes.WORTH, history_notes.CHECK_OLDER, history_notes.REVIEW_OLDER.replace('{{', '{').replace('}}', '}')):
            self.assertFalse(any(older in prompt for prompt in seen))
        self.assertNotIn('read_ids', found)
        self.assertEqual({f['side'] for f in self.facts() if 'coffee' in f['text']}, {'personal'})  # said in a private chat and not about work

    def test_undo_removes_all_of_it_in_one_go_and_nothing_else(self):
        with self.store.connect() as db:
            old = history_notes.history_fact(db, 'You invoice clients within 30 days.', False, False, 9001, '2026-01-02', 'x', 'work')
            own = history_notes.history_fact(db, 'You like the window seat on trains.', False, True, 9002, '2026-01-02', 'y', 'personal')
        _, items = self.life()
        self.ran('wa')
        self.app = self.new_app(self.model(items))
        self.do('start', messages=10)
        self.passes()
        with self.store.connect() as db:
            new = {f['quote'][:8]: f['id'] for f in map(dict, db.execute('SELECT id,quote FROM facts WHERE id>?', (own,)))}
            db.execute('UPDATE facts SET created_at=? WHERE id=?', ('2026-01-02T10:00:00+00:00', old))
            learning_loop.mark_outdated(db, 'history_notes:x', {'target': old, 'by': new['We alway'], 'why': 'newer'}, {})
            joined = db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source,side,scope) VALUES('You run and drink black coffee.','d1',?,'fact','fact','tune','personal','area')", (NOW.isoformat(),)).lastrowid
            db.execute("UPDATE facts SET removed_at=?,merged_into=? WHERE id>? AND quote LIKE 'I always%'", (NOW.isoformat(), f'fact:{joined}', own))  # two of these were joined since
        self.assertNotIn(old, [f['id'] for f in self.facts()])
        self.assertEqual(self.do('undo')['undone'], {'removed': 3, 'back': 1, 'joined': 0})
        self.assertEqual([f['id'] for f in self.facts()], [old, own])
        self.assertEqual(self.do('undo')['undone'], {'removed': 0, 'back': 0, 'joined': 0})

    def test_undo_leaves_a_joined_note_that_also_rests_on_something_else(self):
        with self.store.connect() as db:
            own = history_notes.history_fact(db, 'You like the window seat on trains.', False, True, 9002, '2026-01-02', 'y', 'personal')
        _, items = self.life()
        self.ran('wa')
        self.app = self.new_app(self.model(items))
        self.do('start', messages=10)
        self.passes()
        with self.store.connect() as db:
            joined = db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source,side,scope) VALUES('Coffee and window seats.','d1',?,'fact','fact','tune','personal','area')", (NOW.isoformat(),)).lastrowid
            db.execute("UPDATE facts SET removed_at=?,merged_into=? WHERE id=? OR text LIKE '%coffee%' AND id<>?", (NOW.isoformat(), f'fact:{joined}', own, joined))
        self.assertEqual(self.do('undo')['undone'], {'removed': 3, 'back': 0, 'joined': 1})
        self.assertEqual([f['id'] for f in self.facts()], [joined])

    def test_a_stop_during_a_pass_saves_nothing_of_it(self):
        ids, items = self.life()
        self.ran('wa')
        reply = self.model(items)

        def stopped(prompt, thinking=None):
            self.do('stop')
            return reply(prompt)
        self.app = self.new_app(stopped)
        self.do('start', messages=10)
        self.passes()
        said = self.do('status')['older']
        self.assertEqual((said['state'], said['why'], said['read'], said['kept'], self.facts()), ('stopped', 'you', 0, 0, []))
        self.assertGreater(said['tokens_in'], 0)  # what it used counts all the same

    def test_it_stops_at_the_tokens_at_a_refusal_and_after_three_failures(self):
        for n in range(200):
            self.wa(10 + n, self.line(n))
        self.ran('wa')
        reply, asked = self.model([]), []

        def dear(helpers=None, usage=None):
            def turn(prompt, thinking=None):
                asked.append(prompt)
                usage.append({'input': 6000, 'output': 4000, 'cached': 1000})
                return reply(prompt)
            return turn
        with patch.object(self.app, 'history_notes_turns', dear, create=True):
            self.do('start', messages=200)  # 70,000 tokens: at 11,000 a turn its first pass is over them
            self.passes()
        said = self.do('status')['older']
        self.assertEqual((said['state'], said['why'], said['read'], said['tokens_in'], said['tokens_guessed']), ('stopped', 'tokens', 140, 7 * 7000, False))
        for error, why, turns in ((Refused(), 'refused', 1), (ValueError('x'), 'failed', learn_older.TRIES)):
            asked = []

            def broken(prompt, thinking=None, error=error, asked=asked):
                asked.append(prompt)
                raise error
            self.app = self.new_app(broken)
            self.do('start', messages=200)
            self.passes()
            said = self.do('status')['older']
            self.assertEqual((said['state'], said['why'], said['read'], len(asked)), ('stopped', why, 140, turns))

    def test_it_waits_for_a_review_and_a_do_it_also_mid_pass(self):
        self.wa(10, self.line(1))
        self.ran('wa')
        self.do('start', messages=5)
        self.clock[0] += dt.timedelta(hours=1)
        jobs = {'agent_jobs': [{'id': 'j'}], 'action_jobs': []}
        with patch('machine.app.learn_older.active_work', return_value=jobs):
            self.assertFalse(self.app.learn_older_step({}))
        with patch.object(self.app, 'history_notes_busy', lambda db: True, create=True):
            self.assertFalse(self.app.learn_older_step({}))
        self.app.background_pause = lambda job=None, **k: {'window': 'week'}
        self.assertFalse(self.app.learn_older_step({}))
        self.app.learn_older_run({})  # the budget closed once it ran: nothing read, still to do
        self.app.background_pause = lambda job=None, **k: None
        self.assertEqual(self.do('status')['older']['read'], 0)
        self.passes()
        self.assertEqual(self.do('status')['older']['read'], 1)

    def test_it_waits_for_room_between_the_day_s_reviews_but_not_forever(self):
        self.wa(10, self.line(1))
        self.ran('wa')
        self.do('start', messages=5)
        self.clock[0] += dt.timedelta(hours=1)
        self.app.background_spaced = lambda: False  # a review every ten minutes takes each gap
        with patch('machine.app.learn_older.time.monotonic', return_value=1000.0):
            self.assertFalse(self.app.learn_older_step({}))
        with patch('machine.app.learn_older.time.monotonic', return_value=1000.0 + 1799):
            self.assertFalse(self.app.learn_older_step({}))
        with patch('machine.app.learn_older.time.monotonic', return_value=1000.0 + 1800):
            self.assertTrue(self.app.learn_older_step({}))
        self.app.history_notes_thread.join(20)
        self.assertEqual(self.do('status')['older']['read'], 1)

    def test_the_command_says_counts_only(self):
        self.wa(10, self.line(1))
        self.ran('wa')

        def run(*argv):
            out = io.StringIO()
            with patch.object(cli, 'load_config', return_value={}), patch.object(cli, 'call', side_effect=lambda config, name, args: self.app.action(name, args)), contextlib.redirect_stdout(out):
                cli.main(['learn', 'older', *argv])
            return out.getvalue()
        self.assertIn('Nothing read yet', run())
        self.assertIn('Reading in the background', run('--messages', '10'))
        self.passes()
        said = run('--status')
        self.assertIn('Done: all of them are read.', said)
        self.assertIn('Messages read: 1, 0 to go', said)
        self.assertIn('From 1 chats: 2026 1', said)
        self.assertNotIn('walk', said)
        self.assertIn('Removed 0', run('--undo'))
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            run('--stop', '--undo')


class LearnOlderSealed(LearnOlder):
    protect = True


if __name__ == '__main__':
    unittest.main()
