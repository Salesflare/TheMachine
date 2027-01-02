"""What one learning pass over the owner's messages may do (machine/learning/history_notes.py, learning_budget.py): all it learned goes with one
Undo under Learning, Changes; private life said in new messages never lands on Work; no busy contact fills a sample; the closest people's and the
newest messages go first when not all fit; on Included AI it stays under its own $0.50 a month; and what can change says when it was said.
Made-up people and messages; no model and no network."""
import datetime as dt
import json
import unittest
from unittest.mock import patch

import test_history_notes_channels as base
import test_learn_older as older
from machine.learning import history_notes, learn_older, learning_budget, team_learnings
from machine.learning import loop as learning_loop
from machine.store.facts import history_fact, private_fact

NOW, ME, ACCOUNTS = base.NOW, base.ME, base.ACCOUNTS


class LearningPass(unittest.TestCase):
    event, chat, slack, in_, model, learn, facts = (getattr(base.Channels, name) for name in ('event', 'chat', 'slack', 'in_', 'model', 'learn', 'facts'))
    new_app = older.LearnOlder.new_app

    def setUp(self):
        base.Channels.setUp(self)
        self.accounts = ACCOUNTS

    def wa(self, days, body, who='32470000001', account='wa'):
        return self.event(account, 'whatsapp.message', days, body, {'chat_name': 'Walter Client', 'chat_id': who + '@s.whatsapp.net', 'from_me': True, 'display_text': False})

    def since(self, account='wa'):
        with self.store.connect() as db:
            return history_notes.since(db, account)

    def changes(self):
        with self.store.connect() as db:
            return learning_loop.recent(db)

    def undo(self, change):
        self.assertEqual(self.store.undo_learning(change['id']), {'undone': change['id']})

    COFFEE = {'kind': 'preference', 'text': 'You drink your coffee black.', 'quote': 'I drink my coffee black', 'topic': 'tastes', 'lasts': 'lasting', 'area': 'personal', 'is_about': 'owner'}
    RATE = {'kind': 'fact', 'text': 'Your hourly rate is 50 euros for every new client.', 'quote': 'our hourly rate is 50 euros for every new client'}

    # Undo

    def test_undo_takes_back_a_whole_pass_and_what_it_ended_and_nothing_else(self):
        with self.store.connect() as db:
            learning_loop.ensure(db)
            rate = history_fact(db, 'Your hourly rate is 40 euros for every new client.', False, False, 9001, '2026-01-02', 'x', 'work')
            learning_loop.state_set(db, 'history_notes:slack', json.dumps({'at': '2026-01-02T10:00:00+00:00', 'notes': [], 'every_channel': True}))
            db.execute('UPDATE facts SET created_at=? WHERE id=?', ('2026-01-02T10:00:00+00:00', rate))
        self.slack(3, 'Team: I drink my coffee black, always.')
        self.slack(2, 'Team: our hourly rate is 50 euros for every new client.')
        self.learn('slack', self.model([self.COFFEE, self.RATE]))
        self.assertEqual({f['text'] for f in self.facts()}, {self.COFFEE['text'], self.RATE['text']})
        line = next(c for c in self.changes() if c['kind'] == 'pass')
        self.assertEqual((line['line'], line['undone']), (['From your messages: {}', 2], False))
        self.undo(line)
        self.assertEqual([f['id'] for f in self.facts()], [rate])  # the rate it had ended is back
        self.assertTrue(next(c for c in self.changes() if c['kind'] == 'pass')['undone'])
        self.learn('slack', self.model([self.COFFEE]))  # the same words never bring it back
        self.assertEqual([f['id'] for f in self.facts()], [rate])

    def test_undo_leaves_a_note_the_owner_wrote_since(self):
        self.slack(3, 'Team: I drink my coffee black, always.')
        self.slack(2, 'Team: our hourly rate is 50 euros for every new client.')
        self.learn('slack', self.model([self.COFFEE, self.RATE]))
        mine = next(f['id'] for f in self.facts() if 'rate' in f['text'])
        self.store.edit_fact(mine, 'Your hourly rate is 55 euros for every new client.')
        self.undo(next(c for c in self.changes() if c['kind'] == 'pass'))
        self.assertEqual([f['text'] for f in self.facts()], ['Your hourly rate is 55 euros for every new client.'])

    def test_undo_brings_back_the_private_matter_it_took_the_place_of(self):
        with self.store.connect() as db:
            learning_loop.ensure(db)
            old = private_fact(db, 'You take iron.', 'health', 9001, '2026-01-02', 'x', 'history:whatsapp')
            new = private_fact(db, 'You take iron twice a day.', 'health', 9002, '2026-03-02', 'y', 'history:whatsapp', old)
            change = learning_loop.record(db, 'history_notes:x', 'pass', json.dumps({'from': 'new', 'facts': [new]}), None, '1', '')
        self.undo({'id': change})
        self.assertEqual([f['id'] for f in self.facts()], [old])

    def test_the_line_stays_a_day_however_much_else_changed(self):
        started = patch.object(learning_loop, 'now', lambda: self.clock[0].isoformat())
        started.start()
        self.addCleanup(started.stop)
        with self.store.connect() as db:
            learning_loop.ensure(db)
            learning_loop.record(db, 'history_notes:x', 'pass', json.dumps({'from': 'new', 'facts': []}), None, '3', '')
        self.clock[0] += dt.timedelta(hours=30)
        with self.store.connect() as db:
            for n in range(learning_loop.RECENT + 5):
                learning_loop.record(db, f'tune:{n}', 'fact', n, None, f'Something {n}', '')
        self.assertIn('pass', [c['kind'] for c in self.changes()])
        self.clock[0] += dt.timedelta(days=3)
        self.assertNotIn('pass', [c['kind'] for c in self.changes()])

    def test_a_fact_deleted_for_good_is_never_taken_by_undo(self):
        with self.store.connect() as db:
            learning_loop.ensure(db)
            change = learning_loop.record(db, 'history_notes:x', 'pass', json.dumps({'from': 'new', 'facts': [1, 2]}), None, '2', '')
            learning_loop.forget_facts(db, [1])
            self.assertEqual(json.loads(db.execute('SELECT target FROM learning_changes WHERE id=?', (change,)).fetchone()[0]), {'from': 'new', 'facts': [2]})

    # Private life never on Work

    def test_private_life_said_in_new_messages_never_lands_on_work(self):
        def note(words, topic):
            return {'kind': 'fact', 'text': words.replace('I ', 'You ').replace(' my ', ' your ') + '.', 'quote': words, 'topic': topic, 'area': 'work', 'is_about': 'owner'}
        family, sail, rate, unsaid = 'I have two sons at the school here', 'I sail every summer on the lake', 'I bill new clients 50 euros an hour', 'I swim before breakfast most days'
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('wa:32470000001','person','Walter Client',1,0,'{}')")
        for n, words in enumerate((family, sail, rate, unsaid)):
            self.wa(5 + n, words + ', as you know.')
        self.slack(3, 'Team: I have one daughter at home, so no calls after five.')
        self.learn('slack', self.model([note('I have one daughter at home', 'family')]))
        self.learn('wa', self.model([note(family, 'family'), note(sail, 'tastes'), note(rate, 'work'), note(unsaid, None)]))
        sides = {f['text']: f['side'] for f in self.facts()}
        self.assertEqual(sides, {'You have one daughter at home.': 'personal', 'You have two sons at the school here.': 'personal', 'You sail every summer on the lake.': 'personal',
                                 'You bill new clients 50 euros an hour.': 'work', 'You swim before breakfast most days.': 'personal'})
        with self.store.connect() as db:  # what a Work Fleet may be offered
            shown = [dict(r) for r in db.execute('SELECT * FROM facts WHERE removed_at IS NULL ' + team_learnings._TAUGHT)]
        self.assertEqual([f['text'] for f in shown], ['You bill new clients 50 euros an hour.'])
        # and should a model call a private remark work, one that reads as private stays here all the same
        slip = {**shown[0], 'text': 'Your mother is in hospital for her treatment.'}
        self.assertEqual([f['text'] for f in team_learnings._not_private([*shown, slip])], ['You bill new clients 50 euros an hour.'])
        self.assertEqual(len(team_learnings._not_private([{**slip, 'kept_at': NOW.isoformat()}])), 1)  # the owner said it is right as it is

    # Which messages

    def test_one_busy_contact_never_fills_the_first_sample(self):
        words = ('amber', 'basil', 'cedar', 'delta', 'ember', 'fjord', 'grove', 'heron', 'inlet', 'jetty')
        rows = [{'id': n, 'key': str(n), 'account_id': 'wa', 'to': 'Busy', 'who': 'wa:1', 'title': '', 'occurred_at': f'2026-10-{1 + n % 28:02}T10:00:00+00:00',
                 'text': f'We agreed on {n} boxes of {words[n % 10]} {words[n // 10 % 10]} at {n * 3} euros each, paid by the tenth'} for n in range(500)]
        rows += [{**rows[0], 'id': 1000 + n, 'key': str(1000 + n), 'who': f'wa:{100 + n}', 'to': f'Quiet {n}', 'text': f'The {words[n % 10]} garden opens {words[n // 10]} here'} for n in range(40)]
        taken = history_notes.richest(rows)
        self.assertEqual(len(taken), history_notes.MAX_MESSAGES)
        self.assertTrue({1000 + n for n in range(40)} <= {r['id'] for r in taken})
        before = history_notes.richest(rows, shares=False)  # as an older Machine's first pass took them: learn older leaves out just those
        self.assertFalse({1000 + n for n in range(40)} <= {r['id'] for r in before})

    def test_the_first_pass_keeps_how_its_sample_was_taken(self):
        self.wa(5, 'I never take calls before ten in the morning.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        with self.store.connect() as db:
            self.assertTrue(learn_older._first_pass(db, 'wa')[2])
            db.execute("UPDATE learning_state SET value=json_remove(value,'$.spread') WHERE key='history_notes:wa'")
            self.assertFalse(learn_older._first_pass(db, 'wa')[2])

    def test_when_not_all_fit_the_closest_people_and_the_newest_go_first_and_the_rest_waits(self):
        self.wa(40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        start = self.since()
        with self.store.connect() as db:
            for who, strength in (('32470000001', 1), ('32470000002', 9)):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,?,0,'{}')", ('wa:' + who, 'Person ' + who[-1], strength))
        self.clock[0] += dt.timedelta(hours=1)
        close = [self.wa(1 - n / 100, f'To you {n}: the {older.FILLER[n % 10]} boat leaves at {n} past the hour today') for n in range(20)]
        far = [self.wa(2 - n / 200, f'For them {n}: the {older.FILLER[n // 10 % 10]} {older.FILLER[n % 10]} train leaves at {n} past the hour today') for n in range(200)]
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET strength=10 WHERE id='wa:32470000001'")
        ids = close + far
        with self.store.connect() as db:  # the twenty are to one close person, the others to someone hardly known
            rows = db.execute('SELECT id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(far),)).fetchall()
        self.assertEqual(len(rows), 200)
        seen = []
        with patch.object(history_notes, 'partner_of', lambda kind, meta, piece: 'wa:32470000001' if 'To you' in piece['said'] else 'wa:32470000002'), self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET strength=0.1 WHERE id='wa:32470000002'")
            db.commit()
            found = self.learn('wa', self.model([], seen=seen), after=(start['at'], start['id']))
        read = older.LearnOlder.shown(seen)
        self.assertEqual(read[:history_notes.PER_CHAT], close[::-1][:history_notes.PER_CHAT])  # the close one's newest first, up to their share
        self.assertTrue(set(read[history_notes.PER_CHAT:2 * history_notes.PER_CHAT]) <= set(far))  # then the other has a share too
        left = self.since()
        self.assertEqual((left['id'], left['more'], found['read']), (max(ids), True, len(read)))  # the cursor is at the newest, so what comes in is seen
        self.assertEqual(set(left['pending']), set(ids) - set(read))
        again = []
        self.learn('wa', self.model([], seen=again), after=(left['at'], left['id']))
        self.assertEqual(set(older.LearnOlder.shown(again)) | set(read), set(ids))  # the rest, and nothing twice
        self.assertFalse(set(older.LearnOlder.shown(again)) & set(read))

    def test_past_what_may_wait_the_least_close_and_oldest_go(self):
        self.wa(40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        start = self.since()
        ids = [self.wa(2 - n / 200, f'Trip {n}: the {older.FILLER[n // 10 % 10]} {older.FILLER[n % 10]} train leaves at {n} past the hour today') for n in range(200)]
        with patch.object(history_notes, 'LEFT_MOST', 10):
            found = self.learn('wa', self.model([]), after=(start['at'], start['id']))
        self.assertEqual(found['dropped']['left_out'], 200 - found['read'] - 10)
        self.assertEqual(len(self.since()['pending']), 10)
        self.assertTrue(min(self.since()['pending']) > min(ids))

    def test_the_connection_read_longest_ago_comes_first(self):
        for account in ('wa', 'tg'):
            self.chat(account, {'wa': 'whatsapp.message', 'tg': 'telegram.message'}[account], 30, 'I never take calls before ten in the morning.')
            self.in_(account)
        self.learn('tg', self.model([]))
        self.clock[0] += dt.timedelta(hours=1)
        self.learn('wa', self.model([]))
        self.clock[0] += dt.timedelta(days=2)
        for account in ('wa', 'tg'):
            self.chat(account, {'wa': 'whatsapp.message', 'tg': 'telegram.message'}[account], 0, 'I never take calls after six in the evening either.')
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, ACCOUNTS, base.CONFIG), ['tg', 'wa'])

    # Its own part of Included AI

    def included(self, app, model='included/gpt-6-luna'):
        app.config['model'] = model
        patcher = patch.object(base.a.sys.modules['machine.app.history_notes'], 'openclaw_model', lambda config: config['model'])
        patcher.start()
        self.addCleanup(patcher.stop)
        return app

    def test_learning_stays_under_its_part_of_a_month_spread_over_its_days(self):
        self.clock[0] = dt.datetime(2026, 12, 1, 8, tzinfo=dt.timezone.utc)
        days = []
        for _ in range(31):
            passes = 0
            while True:
                with self.store.connect() as db:
                    if not learning_budget.room(db):
                        break
                learning_budget.spend(self.store, 0.014)
                passes += 1
            days.append(passes)
            self.clock[0] += dt.timedelta(days=1)
        self.assertLessEqual(sum(days) * 0.014, learning_budget.MONTH_USD)
        self.assertGreater(sum(days) * 0.014, 0.9 * learning_budget.MONTH_USD - learning_budget.PASS_USD)
        self.assertTrue(all(n in (1, 2) for n in days[:25]), days)
        with self.store.connect() as db:  # January: a new month
            self.assertEqual(learning_budget.used(db), (0.0, 0.0))
            self.assertTrue(learning_budget.room(db))

    def test_a_pass_that_costs_the_most_keeps_the_month_under_it_too(self):
        self.clock[0] = dt.datetime(2026, 12, 31, 8, tzinfo=dt.timezone.utc)
        spent = 0
        while True:
            with self.store.connect() as db:
                if not learning_budget.room(db):
                    break
            learning_budget.spend(self.store, learning_budget.PASS_USD)
            spent += learning_budget.PASS_USD
        self.assertLessEqual(round(spent, 6), learning_budget.MONTH_USD)
        self.assertGreater(spent, 0.4)

    def test_every_turn_on_included_ai_is_counted_and_none_on_their_own_ai(self):
        app = self.included(self.new_app(lambda prompt, thinking=None: 'x' * 4000))
        app.history_notes_turns({})('y' * 40000)
        with self.store.connect() as db:
            month, day = learning_budget.used(db)
        self.assertAlmostEqual(month, 10000 * 0.1 / 1e6 + learning_budget.THOUGHT * 1000 * 0.5 / 1e6)
        self.assertEqual(month, day)
        own = self.new_app(lambda prompt, thinking=None: 'x')
        own.config['model'] = 'openai/gpt-6.2-sol'
        own.history_notes_turns({})('y' * 40000)
        with self.store.connect() as db:
            self.assertEqual(learning_budget.used(db), (month, day))
        learning_budget.spend(self.store, 1)
        self.assertTrue(app.learning_waits())
        self.assertFalse(own.learning_waits())

    def test_what_the_turn_says_it_used_is_what_counts(self):
        usage = []

        def ask(prompt, thinking=None):
            usage.append({'input': 1000, 'cached': 500, 'output': 200})
            return 'x'
        learning_budget.counted(self.store, 'included/gpt-6-luna', ask, usage)('y' * 999999)
        with self.store.connect() as db:
            self.assertAlmostEqual(learning_budget.used(db)[0], (1500 * 0.1 + 200 * 0.5) / 1e6)

    def test_a_used_part_holds_new_and_older_messages_and_nothing_moves(self):
        self.wa(5, 'I never take calls before ten in the morning.')
        self.in_('wa')
        asked = []
        app = self.included(self.new_app(lambda prompt, thinking=None: asked.append(prompt) or '{"items": []}'))
        learning_budget.spend(self.store, learning_budget.MONTH_USD)
        with patch.object(type(self.store), 'first_magic_done', lambda *args: True):
            self.assertFalse(app.history_notes_step({}))
            learn_older.start(self.store, 10)
            self.assertFalse(app.learn_older_step({}))
            self.assertTrue(app.learn_older_report(learn_older.STATE)['waits'])
            self.assertEqual((asked, self.since()), ([], None))
            learn_older.end(self.store, 'you')
            self.clock[0] = dt.datetime(2027, 1, 1, 8, tzinfo=dt.timezone.utc)
            self.assertTrue(app.history_notes_step({}))
            app.history_notes_thread.join(20)
        self.assertEqual(len(asked), 1)

    def test_it_leaves_the_last_of_the_whole_month_to_the_owner(self):
        app = self.included(self.new_app(self.model([])))
        self.assertFalse(app.learning_waits())
        with patch('time.time', lambda: 1000.0):
            app.included_budget_seen = (0, {'used': 8.5, 'drafts_used': 1, 'cap': 10, 'resets_at': 2000.0})
            self.assertTrue(app.learning_waits())
            app.included_budget_seen = (0, {'used': 2, 'drafts_used': 1, 'cap': 10, 'resets_at': 2000.0})
            self.assertFalse(app.learning_waits())

    # What was so then

    HOME = {'kind': 'fact', 'text': 'You live in a flat in Ghent.', 'quote': 'I live in a flat in Ghent', 'topic': 'other', 'lasts': 'can change', 'then': 'You lived in a flat in Ghent.',
            'area': 'personal', 'is_about': 'owner'}

    def test_a_very_old_message_says_when_what_can_change_was_so(self):
        self.slack(1000, 'I live in a flat in Ghent, near the river.')
        self.slack(900, 'I never take calls before ten in the morning.')
        self.slack(800, 'I was born in Ostend, by the sea.')
        self.slack(700, 'I train for the marathon of May every evening.')
        self.learn('slack', self.model([
            self.HOME, {'kind': 'preference', 'text': 'You never take calls before ten in the morning.', 'quote': 'I never take calls before ten in the morning', 'topic': 'habits', 'lasts': 'can change',
                        'then': 'You never took calls before ten in the morning.'},
            {**self.HOME, 'text': 'You were born in Ostend.', 'quote': 'I was born in Ostend', 'lasts': 'lasting', 'then': ''},
            {**self.HOME, 'text': 'You train for the marathon of May.', 'quote': 'I train for the marathon of May', 'lasts': 'passing', 'then': ''}]))
        self.assertEqual({f['text'] for f in self.facts()}, {'In March 2024 you lived in a flat in Ghent; that may have changed since.', 'You never take calls before ten in the morning.',
                                                             'You were born in Ostend.'})

    def test_only_very_old_messages_are_asked_how_it_was_then(self):
        seen = []
        self.slack(200, 'I live in a flat in Ghent, near the river.')
        self.learn('slack', self.model([self.HOME], seen))
        self.assertIn('"topic"', seen[0])
        self.assertNotIn('"then"', seen[0])
        self.chat('wa', 'whatsapp.message', 700, 'I live in a flat in Ghent, near the river.')
        seen.clear()
        self.learn('wa', self.model([self.HOME], seen))
        self.assertIn('dated before 2025-12-10 also has "lasts"', seen[0])

    TWO = ({'text': 'You swim every Monday before work.', 'quote': 'I swim every Monday before work'}, {'text': 'You bake bread on Sundays.', 'quote': 'I bake bread on Sundays'})

    def broken(self, spoil, always=False):
        """What is kept of two messages when the first answer (or each one) is spoiled, what was read, and the questions for notes."""
        ids = [self.slack(6, 'I swim every Monday before work, so I start at ten.'), self.slack(5, 'I bake bread on Sundays, always two loaves.')]
        asked, model = [], self.model([{**self.HOME, 'kind': 'fact', 'topic': 'habits', **i} for i in self.TWO])

        def ask(prompt, thinking=None):
            answer = model(prompt, thinking)
            if prompt.startswith('Below are older messages'):
                asked.append(prompt)
                return spoil(answer) if always or len(asked) == 1 else answer
            return answer
        found = self.learn('slack', ask)
        return sorted(f['text'] for f in self.facts()), found['read'], [sum(f'H{i} |' in p for i in ids) for p in asked]

    def test_a_stray_sign_after_a_whole_list_loses_nothing(self):
        self.assertEqual(self.broken(lambda a: a[:-1] + ' \u0d14"}'), (['You bake bread on Sundays.', 'You swim every Monday before work.'], 2, [2]))

    def test_an_answer_that_breaks_off_keeps_what_is_whole_and_asks_only_for_the_rest(self):
        self.assertEqual(self.broken(lambda a: a[:-20]), (['You bake bread on Sundays.', 'You swim every Monday before work.'], 2, [2, 1]))

    def test_a_note_without_its_quote_is_asked_again_and_the_other_stays(self):
        def spoil(answer):
            items = json.loads(answer)['items']
            return json.dumps({'items': [{k: v for k, v in items[0].items() if k != 'quote'}, *items[1:]]})
        self.assertEqual(self.broken(spoil), (['You bake bread on Sundays.', 'You swim every Monday before work.'], 2, [2, 1]))

    def test_twice_no_list_and_the_messages_stay_unread(self):
        self.assertEqual(self.broken(lambda a: 'sorry', always=True), ([], 0, [2, 2]))

    def test_an_answer_is_read_as_far_as_it_is_whole(self):
        for text, want in (('{"N1": {"right": true}, "N2": {"ri', {'N1': {'right': True}}), ('Here: {"items": []} \u0d14"}', {'items': []}),
                           ('{"items": [{"a": 1}, {"b"', {'items': [{'a': 1}], 'broken': True}), ('sorry', {}), ('', {}), ('{"items": 3', {'items': 3}), ('{1: 2}', {})):
            self.assertEqual(history_notes._members(text), want, text)

    def test_the_full_date_of_a_message_becomes_its_month(self):
        said = 'You have two sons, 4 and 7 on 30 September 2024.'
        self.assertEqual(history_notes.month_only(said, '2024-09-30T10:00:00+00:00'), 'You have two sons, 4 and 7 in September 2024.')
        self.assertEqual(history_notes.month_only(said, '2024-10-02T10:00:00+00:00'), said)

    def test_a_topic_given_as_the_kind_never_fails_the_turn(self):
        self.slack(5, 'I swim every Monday before work, so I start at ten.')
        found = self.learn('slack', self.model([{**self.HOME, 'kind': 'habit', 'topic': 'habits', 'text': 'You swim every Monday before work.', 'quote': 'I swim every Monday before work'}]))
        self.assertEqual((found['read'], [f['text'] for f in self.facts()]), (1, ['You swim every Monday before work.']))

    def test_a_recent_message_is_said_as_it_is(self):
        self.slack(200, 'I live in a flat in Ghent, near the river.')
        self.learn('slack', self.model([self.HOME]))
        self.assertEqual([f['text'] for f in self.facts()], ['You live in a flat in Ghent.'])

    def test_a_newer_message_takes_the_place_of_what_was_so_then(self):
        self.slack(1000, 'I live in a flat in Ghent, near the river.')
        self.in_('slack')
        self.learn('slack', self.model([self.HOME]))
        start = self.since('slack')
        self.clock[0] += dt.timedelta(days=2)
        self.slack(-1, 'Yes, I live in a flat in Ghent by the station these days.')
        self.clock[0] += dt.timedelta(days=8)

        def review(prompt):
            return {'rules': [{'text': 'You live in a flat in Ghent.', 'from': ['N1', 'N2']}]} if 'on Learning' in prompt else {}
        self.learn('slack', self.model([self.HOME], review=review), after=(start['at'], start['id']))
        self.assertEqual([f['text'] for f in self.facts()], ['You live in a flat in Ghent.'])

    # Old endings

    def test_old_notes_on_what_cannot_change_lose_the_ending_once_with_undo(self):
        ends = history_notes.MAY_HAVE_CHANGED
        was = ['In March 2019 you moved to Ghent in 2012' + ends[1], 'In April 2026 you had two sons, 4 and 7' + ends[0], 'In March 2019 you lived in a flat in Ghent' + ends[1]]
        with self.store.connect() as db:
            learning_loop.ensure(db)
            ids = [history_fact(db, text, False, False, 9001 + n, '2019-03-02', f'quote {n}', 'personal') for n, text in enumerate(was)]
            tore = private_fact(db, 'In May 2020 you tore your knee in 2014' + ends[1], 'health', 9009, '2020-05-02', 'z', 'history:whatsapp')
            learn_older.save(db, {'facts': {str(ids[1]): 'family', str(ids[2]): 'other'}})
        with self.store.connect() as db:
            history_notes.plain_once(db)
        texts = {f['id']: f['text'] for f in self.facts()}
        self.assertEqual(texts, {ids[0]: 'You moved to Ghent in 2012.', ids[1]: 'In April 2026 you had two sons, 4 and 7.', ids[2]: was[2], tore: texts[tore]})
        line = next(c for c in self.changes() if c['kind'] == 'plain')
        self.assertEqual(line['line'][1], 2 + (texts[tore] == 'You tore your knee in 2014.'))
        self.undo(line)
        self.assertEqual([f['text'] for f in self.facts()][:3], was)
        with self.store.connect() as db:
            self.assertIsNone(history_notes.plain_once(db))  # one time
        self.assertEqual([f['text'] for f in self.facts()][:3], was)


class LearningPassSealed(LearningPass):
    protect = True


if __name__ == '__main__':
    unittest.main()
