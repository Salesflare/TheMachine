"""Notes from the owner's own messages on every channel (history_notes.py): Slack, WhatsApp, Telegram, Signal, LinkedIn,
X, Teams and Intercom go through the same pass as email, from what is already stored (no source is asked anything).
Only the owner's own words count, a Slack member is named and never an id, each note keeps the message it came from,
who heard it decides where it holds, a removed note never comes back, a newer message ends an older note and older
history never ends a newer one. After a connection's first pass, later passes read what came in since its cursor,
which moves only with the notes it saved; they wait for enough new messages, step aside while a review or a
preparation runs, and never make a to-do or a promise."""
import datetime as dt
import importlib.util
import json
import re
import socket
import tempfile
import unittest
from pathlib import Path

from seams import patch_everywhere

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location('history_notes_channels_assistant', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
import history_notes  # noqa: E402
import history_notes_app  # noqa: E402
import learning_loop  # noqa: E402
import team_learnings  # noqa: E402
from machine.store import history as history_store  # noqa: E402
from machine.store.facts import history_fact  # noqa: E402

NOW = dt.datetime(2026, 12, 10, 12, tzinfo=dt.timezone.utc)
ME = 'sam@acme.example'
OWNER_SLACK = 'U0OWNER001'
DANA_SLACK = 'U0DANA0002'
ACCOUNTS = [{'id': 'slack', 'service': 'slack', 'user_id': OWNER_SLACK, 'boundary': 'work:acme'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal'},
            {'id': 'tg', 'service': 'telegram', 'boundary': 'personal'},
            {'id': 'sig', 'service': 'signal', 'boundary': 'personal'},
            {'id': 'li', 'service': 'linkedin', 'boundary': 'work:acme'},
            {'id': 'x', 'service': 'x', 'boundary': 'work:acme'},
            {'id': 'teams', 'service': 'teams', 'boundary': 'work:acme'},
            {'id': 'ic', 'service': 'intercom', 'boundary': 'work:acme'}]
CONFIG = {'accounts': ACCOUNTS, 'owner_name': 'Sam Owner'}
WALTER = 'email:walter@client.example'


class Channels(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.store.config = CONFIG
        self.store.accounts = ACCOUNTS
        self.clock = [NOW]
        started = patch_everywhere(a, 'now', lambda: self.clock[0].isoformat())
        started.start()
        self.addCleanup(started.stop)
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','Walter Client',1,0,'{}')", (WALTER,))
            db.execute("INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)", ('slack:' + DANA_SLACK, 'Dana Lee', None, NOW.isoformat()))
        self.n = 0

    def event(self, account, kind, days, body, meta, history=False, title=''):
        self.n += 1
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f's{self.n}', 'kind': kind, 'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(),
                                              'title': title or body[:60], 'body': body, 'metadata': meta, 'deleted': False}], history=history)
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, f's{self.n}')).fetchone()[0]

    def slack(self, days, body, mine=True, channel='general', connect=False, user=None, history=False):
        meta = {'channel_id': 'C1', 'channel_name': channel, 'conversation_type': 'channel', 'user_id': user or (OWNER_SLACK if mine else DANA_SLACK),
                'message_ts': '1.1', 'thread_ts': '1.1', **({'slack_connect': True} if connect else {})}
        return self.event('slack', 'slack.message', days, body, meta, history)

    def chat(self, account, kind, days, body, mine=True, name='Walter Client', **more):
        return self.event(account, kind, days, body, {'chat_name': name, 'from_me': mine, **more})

    def in_(self, *accounts):
        with self.store.connect() as db:
            for account in accounts:
                history_store.save(db, account, {}, NOW.isoformat(), 10, NOW.isoformat(), True, 365)
                db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)", ('first_import:' + account, NOW.isoformat()))

    def model(self, items, seen=None, review=None):
        def reply(prompt, thinking=None):
            if seen is not None:
                seen.append(prompt)
            if prompt.startswith('Below are older messages'):
                out = []
                for it in items:
                    found = re.search(r'H(\d+) \|[^\n]*\n<<<[^\n]*' + re.escape(it['quote'][:20]), prompt)
                    if found:
                        out.append({'message': 'H' + found.group(1), 'area': 'work', 'holds_for': 'everyone', 'because': it['quote'], **it})
                return json.dumps({'items': out})
            return json.dumps(review(prompt) if review else {})
        return reply

    def learn(self, account, ask, after=None):
        found = history_notes.run(self.store, ACCOUNTS, [account], {ME}, 'December 10, 2026', ask, after=after,
                                  done=lambda db, found: history_notes.mark_read(db, [account], found))
        return found

    def facts(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT id,text,source,side,scope,quote,decision_id FROM facts WHERE removed_at IS NULL ORDER BY id')]

    def count(self, table):
        with self.store.connect() as db:
            return db.execute(f'SELECT count(*) FROM {table}').fetchone()[0]

    # per channel

    def test_every_chat_channel_reads_only_the_owners_own_words_from_what_is_stored(self):
        cases = [('wa', 'whatsapp.message'), ('tg', 'telegram.message'), ('sig', 'signal.message'), ('li', 'linkedin.message'), ('x', 'x.dm')]
        mine = {}
        for account, kind in cases:
            mine[account] = self.chat(account, kind, 30, f'I never take calls before 10 on {kind.split(".")[0]} days, mornings are for deep work.')
            self.chat(account, kind, 29, f'We always pay invoices within 60 days, said the client on {kind}.', mine=False)
            self.chat(account, kind, 28, f'Forwarded: our refund window is 90 days per the {kind} policy.', forwarded=True)
        for account, kind in cases:
            seen = []
            self.learn(account, self.model([{'kind': 'preference', 'text': 'You never take calls before 10.', 'quote': 'I never take calls before 10'}], seen=seen))
            self.assertIn('I never take calls before 10', seen[0])
            self.assertNotIn('pay invoices within 60 days', seen[0])  # someone else's words
            self.assertNotIn('refund window', seen[0])  # a forward is not theirs
            self.assertIn(f"| {history_notes.channel(kind)} | to Walter Client\n", seen[0])
        [fact] = self.facts()  # one rule said on five channels is kept once
        self.assertEqual(fact['source'], 'history:whatsapp')
        self.assertEqual(fact['decision_id'], f"history:{(NOW - dt.timedelta(days=30)).date()}:{mine['wa']}")  # its message, to rebuild it from
        self.assertEqual(fact['quote'], 'I never take calls before 10')

    def test_slack_names_people_never_by_id_and_reads_only_the_owners_messages(self):
        own = self.slack(20, f'<@{DANA_SLACK}> owns every customer refund from now on, she signs off each one.')
        self.slack(19, 'I always approve refunds myself, everyone knows that.', mine=False)
        self.slack(18, 'Bot says: deploy finished in 4 minutes and every check passed today.', user='U0BOT00003')
        seen = []
        self.learn('slack', self.model([{'kind': 'responsibility', 'text': 'Dana Lee owns every customer refund.', 'quote': '@Dana Lee owns every customer refund',
                                         'does_it': 'Dana Lee'}], seen=seen))
        self.assertIn('@Dana Lee owns every customer refund', seen[0])
        self.assertNotRegex(seen[0], r'\bU0[A-Z0-9]{8}\b')  # no raw member id reaches the prompt
        self.assertNotIn('approve refunds myself', seen[0])
        self.assertNotIn('deploy finished', seen[0])
        [fact] = self.facts()
        self.assertEqual((fact['source'], fact['decision_id'].rsplit(':', 1)[1]), ('history:slack', str(own)))
        self.assertNotIn(DANA_SLACK, fact['text'] + fact['quote'])

    def test_teams_and_intercom_read_the_owners_parts_only(self):
        self.event('teams', 'teams.message', 15, 'We never discount annual plans by more than 15 percent, for anyone.',
                   {'chat_name': 'Pricing', 'chat_kind': 'group', 'from_me': True, 'to': ['pat@acme.example', 'mo@acme.example']})
        body = ('Hello, can I get a refund?\n1765000000 · Casey Customer · comment: I bought the wrong plan, please refund it.\n'
                '1765000100 · Sam Owner · comment: We refund any plan within 30 days of purchase, no questions asked.\n'
                '1765000200 · Pat Teammate · comment: Our support hours are 9 to 5 on weekdays only.')
        self.event('ic', 'intercom.conversation', 10, body, {'conversation_id': '1', 'contact_name': 'Casey Customer',
                                                              'author_addresses': {'Sam Owner': ME, 'Pat Teammate': 'pat@acme.example', 'Casey Customer': 'casey@buyer.example'}})
        seen = []
        ask = self.model([{'kind': 'rule', 'text': 'You never discount annual plans by more than 15 percent.', 'quote': 'We never discount annual plans by more than 15 percent'},
                          {'kind': 'fact', 'text': 'You refund any plan within 30 days of purchase.', 'quote': 'We refund any plan within 30 days of purchase'}], seen=seen)
        self.learn('teams', ask)
        self.learn('ic', ask)
        prompts = '\n'.join(seen)
        self.assertNotIn('support hours', prompts)  # a teammate's part
        self.assertNotIn('wrong plan', prompts)  # the customer's
        self.assertEqual(sorted(f['source'] for f in self.facts()), ['history:intercom', 'history:teams'])
        # told only to their own colleagues in Teams: how they work for everyone
        self.assertEqual([f['scope'] for f in self.facts() if f['source'] == 'history:teams'], ['area'])

    # scope and sharing

    def test_who_heard_it_decides_where_a_chat_note_holds(self):
        self.slack(30, 'We ship every order within 2 working days, that is our promise to customers.')  # their own Slack: their own people
        self.slack(29, 'For you we keep the old price of 40 euros per seat until June next year.', channel='shared-buyer', connect=True)
        self.chat('wa', 'whatsapp.message', 28, 'For you the rate stays at 90 an hour, as agreed when we started.')  # a DM with a known person
        self.chat('tg', 'telegram.message', 27, 'In this group the rate stays at 70 an hour for every one of you.', name='Climbing crew', chat_kind='group')
        ask = self.model([{'kind': 'fact', 'text': 'You ship every order within 2 working days.', 'quote': 'We ship every order within 2 working days', 'holds_for': ''},
                          {'kind': 'fact', 'text': 'You keep the old price of 40 euros per seat until June.', 'quote': 'we keep the old price of 40 euros per seat until June', 'holds_for': ''},
                          {'kind': 'fact', 'text': 'Walter Client has a rate of 90 an hour.', 'quote': 'the rate stays at 90 an hour', 'holds_for': ''},
                          {'kind': 'fact', 'text': 'The rate is 70 an hour for the climbing crew.', 'quote': 'the rate stays at 70 an hour', 'holds_for': ''}])
        for account in ('slack', 'wa', 'tg'):
            self.learn(account, ask)
        scopes = {f['text']: f['scope'] for f in self.facts()}
        self.assertEqual(scopes, {'You ship every order within 2 working days.': 'area',
                                  'Walter Client has a rate of 90 an hour.': 'with:' + WALTER})  # a Slack Connect or group deal with nobody known: not kept

    def test_a_personal_chat_note_stays_out_of_what_goes_to_the_team(self):
        self.chat('wa', 'whatsapp.message', 10, 'I keep Wednesday evenings free for choir practice, every single week.')
        self.learn('wa', self.model([{'kind': 'preference', 'text': 'You keep Wednesday evenings free for choir practice.',
                                       'quote': 'I keep Wednesday evenings free for choir practice', 'area': 'personal'}]))
        [fact] = self.facts()
        self.assertEqual((fact['side'], fact['source']), ('personal', 'history:whatsapp'))
        with self.store.connect() as db:
            shared = db.execute('SELECT id FROM facts WHERE 1=1 ' + team_learnings._owner_facts(db)).fetchall()
        self.assertEqual(shared, [])

    # dedup, removed, newer

    def test_what_is_learned_already_is_not_learned_again(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('You never take calls before 10.','d1',?,'fact')", (NOW.isoformat(),))
        self.chat('wa', 'whatsapp.message', 5, 'Sorry, I never take calls before 10, mornings are for deep work.')
        found = self.learn('wa', self.model([{'kind': 'preference', 'text': 'You never take calls before 10.', 'quote': 'I never take calls before 10'}]))
        self.assertEqual(len(self.facts()), 1)
        self.assertEqual(found['dropped'].get('duplicate'), 1)

    def test_a_rule_said_again_in_a_chat_of_the_other_area_is_kept_once(self):
        with self.store.connect() as db:
            history_fact(db, 'You do not take Sunday events; Sunday is your family day.', False, True, 1, '2026-10-01',
                         "we don't take Sunday events. ever. that's family day for me", 'work')
        self.chat('wa', 'whatsapp.message', 5, 'ok decided, no more Sunday gigs for me, Sundays are for us and the kids')

        def review(prompt):
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            return {'rules': [{'text': 'You do not take Sunday events; Sunday is your family day.', 'from': sorted(notes)}]}
        found = self.learn('wa', self.model([{'kind': 'preference', 'text': "You don't take Sunday gigs; Sundays are for your kids.",
                                              'quote': 'no more Sunday gigs for me, Sundays are for us and the kids', 'area': 'personal'}], review=review))
        self.assertEqual([f['source'] for f in self.facts()], ['history:email'])
        self.assertEqual(found['dropped'].get('same_meaning'), 1)

    def test_a_removed_note_is_never_learned_again_from_the_same_or_like_words(self):
        with self.store.connect() as db:
            gone = history_fact(db, 'You only send contracts as PDF files.', False, True, 1, '2026-01-01', 'I only send contracts as PDF files, never Word', 'work')
            db.execute('UPDATE facts SET removed_at=? WHERE id=?', (NOW.isoformat(), gone))
        self.slack(5, 'Reminder: I only send contracts as PDF files, never Word, so please export first.')
        found = self.learn('slack', self.model([{'kind': 'preference', 'text': 'Contracts go out as PDF.', 'quote': 'I only send contracts as PDF files, never Word'}]))
        self.assertEqual(self.facts(), [])
        self.assertEqual(found['dropped'].get('forgotten'), 1)

    def test_a_newer_chat_message_ends_an_older_learned_note_and_older_history_never_ends_a_newer_one(self):
        with self.store.connect() as db:
            old = history_fact(db, 'Your deposit is 30 percent on every kitchen renovation.', False, False, 1, '2026-03-01',
                               'our deposit is 30 percent on every kitchen renovation', 'work')
            newer = history_fact(db, 'Your minimum order is 50 units for every wholesale customer.', False, False, 2, '2026-11-01',
                                 'our minimum order is 50 units for every wholesale customer', 'work')
        self.slack(10, 'Heads up team: our deposit is 40 percent on every kitchen renovation from now on.')
        self.slack(300, 'Our minimum order is 20 units for every wholesale customer, as always.', history=True)  # older history, arriving now
        self.clock[0] = NOW + dt.timedelta(days=1)  # a later day than the notes on Learning were made
        found = self.learn('slack', self.model([
            {'kind': 'fact', 'text': 'Your deposit is 40 percent on every kitchen renovation.', 'quote': 'our deposit is 40 percent on every kitchen renovation'},
            {'kind': 'fact', 'text': 'Your minimum order is 20 units for every wholesale customer.', 'quote': 'Our minimum order is 20 units for every wholesale customer'}]))
        texts = {f['text'] for f in self.facts()}
        self.assertEqual(texts, {'Your deposit is 40 percent on every kitchen renovation.', 'Your minimum order is 50 units for every wholesale customer.'})
        self.assertEqual(found['dropped'].get('older_than_learned'), 1)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT merged_into FROM facts WHERE id=?', (old,)).fetchone()[0], f'outdated:{old}')  # set aside, never deleted
            change = db.execute("SELECT id FROM learning_changes WHERE kind='outdated' AND target=?", (str(old),)).fetchone()[0]
            self.assertIsNotNone(db.execute('SELECT 1 FROM facts WHERE id=? AND removed_at IS NULL', (newer,)).fetchone())
        with self.store.connect() as db:
            learning_loop.undo(db, change)  # the owner's Undo brings it back
            self.assertIsNotNone(db.execute('SELECT 1 FROM facts WHERE id=? AND removed_at IS NULL', (old,)).fetchone())

    def test_the_review_turn_may_end_a_note_on_learning_by_meaning_with_the_newer_note(self):
        with self.store.connect() as db:
            old = history_fact(db, 'Pat handles every supplier payment.', False, False, 1, '2026-02-01', 'Pat handles every supplier payment', 'work')
        self.slack(4, 'From this month on Morgan handles all the vendor bills and bank transfers for us.')
        self.clock[0] = NOW + dt.timedelta(days=1)

        def review(prompt):
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            new = next(k for k, v in notes.items() if 'Morgan' in v)
            on = next(k for k, v in notes.items() if 'Pat' in v)
            return {'rules': [{'text': notes[new].split(' (from:')[0], 'from': [new]}], 'ended': [on], 'by': {on: new}}
        self.learn('slack', self.model([{'kind': 'responsibility', 'text': 'Morgan handles all the vendor bills and bank transfers.',
                                         'quote': 'Morgan handles all the vendor bills and bank transfers', 'does_it': 'Morgan'}], review=review))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT merged_into FROM facts WHERE id=?', (old,)).fetchone()[0], f'outdated:{old}')

    # later passes: cursor, waiting, resuming

    def test_later_passes_read_what_came_in_since_and_resume_after_a_failure(self):
        self.chat('wa', 'whatsapp.message', 40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        with self.store.connect() as db:
            first = history_notes.since(db, 'wa')
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), [])  # nothing new
        self.clock[0] = NOW + dt.timedelta(hours=1)
        for n in range(history_notes.MIN_NEW):
            self.chat('wa', 'whatsapp.message', 1, f'Quick note number {n}: we always invoice on the first working day of the month.')
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), [])  # at most once a day
        self.clock[0] = NOW + dt.timedelta(days=1, hours=1)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), ['wa'])
        after = (first['at'], first['id'])

        def broken(prompt, thinking=None):
            raise RuntimeError('cut off')
        with self.assertRaises(RuntimeError):
            self.learn('wa', broken, after=after)
        with self.store.connect() as db:
            self.assertEqual(history_notes.since(db, 'wa')['id'], first['id'])  # nothing moved: the same messages again
        seen = []
        found = self.learn('wa', self.model([{'kind': 'fact', 'text': 'You invoice on the first working day of the month.',
                                              'quote': 'we always invoice on the first working day of the month'}], seen=seen), after=after)
        self.assertNotIn('book flights', seen[0])  # read before: never again
        self.assertEqual(found['read'], history_notes.MIN_NEW)
        with self.store.connect() as db:
            moved = history_notes.since(db, 'wa')
        self.assertGreater(moved['id'], first['id'])
        self.assertEqual([f['source'] for f in self.facts()], ['history:whatsapp'])
        self.assertEqual(self.learn('wa', self.model([]), after=(moved['at'], moved['id']))['read'], 0)

    def test_a_later_pass_waits_for_enough_new_messages_unless_they_waited_a_week(self):
        self.chat('wa', 'whatsapp.message', 1, 'I never take calls before 10, mornings are for deep work.')
        calls = []
        found = self.learn('wa', lambda p, thinking=None: calls.append(p) or '{}', after=('', 0))
        self.assertEqual((found['waiting'], calls), (1, []))  # no model turn for one message
        self.clock[0] = NOW + dt.timedelta(days=history_notes.WAIT_DAYS + 1)
        found = self.learn('wa', lambda p, thinking=None: calls.append(p) or '{}', after=('', 0))
        self.assertEqual((found['read'], len(calls)), (1, 1))

    def test_an_existing_mailbox_pass_counts_as_read_up_to_its_day(self):
        self.store.config = {**CONFIG, 'accounts': [{'id': 'work', 'service': 'gmail', 'boundary': 'work:acme'}]}
        old = self.event('work', 'gmail.message', 50, 'We always invoice monthly.', {'from': ME, 'to': 'pat@acme.example', 'labels': ['SENT']}, history=True)
        with self.store.connect() as db:
            learning_loop.ensure(db)
            learning_loop.state_set(db, 'history_notes:work', json.dumps({'at': NOW.isoformat(), 'kept': 1}))
            self.assertEqual(history_notes.since(db, 'work')['id'], old)

    # never to-dos, yields, no network

    def test_backfill_makes_no_todo_no_promise_and_calls_nothing_outside(self):
        self.chat('wa', 'whatsapp.message', 200, "I'll send you the signed contract tomorrow morning, promise.")
        self.chat('wa', 'whatsapp.message', 100, 'Can you call the plumber for me today about the leak?')
        self.slack(50, 'We always invoice on the first working day of the month, net 30.', history=True)
        before = (self.count('suggestions'), self.count('promises'))
        real = socket.socket.connect

        def refuse(*args, **kwargs):
            raise AssertionError('a pass never goes on the network')
        socket.socket.connect = refuse
        try:
            for account in ('wa', 'slack'):
                self.learn(account, self.model([{'kind': 'fact', 'text': 'You invoice on the first working day of the month, net 30.',
                                                 'quote': 'We always invoice on the first working day of the month, net 30'}]))
        finally:
            socket.socket.connect = real
        self.assertEqual((self.count('suggestions'), self.count('promises')), before)
        self.assertEqual(len(self.facts()), 1)

    def test_a_pass_steps_aside_while_a_review_or_a_preparation_runs(self):
        app = object.__new__(a.App)
        app.store, app.config = self.store, CONFIG
        app.background_pause = lambda job=None, **k: None
        app.background_spaced = lambda: True
        app.background_started = lambda: None
        app.owner_emails = lambda: {ME}
        app.history_notes_model = self.model([])
        self.chat('wa', 'whatsapp.message', 5, 'I never take calls before 10, mornings are for deep work.')
        self.in_('wa')
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_card_shown',?)", (NOW.isoformat(),))
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at) VALUES('r1','running',?,?)", (NOW.isoformat(), NOW.isoformat()))
        self.assertFalse(app.history_notes_step({}))
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='ok'")
            db.execute('CREATE TABLE IF NOT EXISTS preparation_runs(job_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,session_job_id TEXT NOT NULL,'
                       'status TEXT NOT NULL,started_at TEXT NOT NULL,finished_at TEXT,history_read INTEGER NOT NULL DEFAULT 0)')
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('j','s','j','running',?)", (NOW.isoformat(),))
        self.assertFalse(app.history_notes_step({}))
        with self.store.connect() as db:
            db.execute('UPDATE preparation_runs SET finished_at=?', (NOW.isoformat(),))
        self.assertTrue(app.history_notes_step({}))
        app.history_notes_thread.join(10)

    def test_a_connection_a_teammate_shared_or_with_signals_off_is_never_read(self):
        accounts = [{'id': 'wa', 'service': 'whatsapp', 'shared': True}, {'id': 'tg', 'service': 'telegram', 'signals': False}]
        self.in_('wa', 'tg')
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, accounts, {'accounts': accounts}), [])


if __name__ == '__main__':
    unittest.main()
