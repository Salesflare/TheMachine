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
            {'id': 'ic', 'service': 'intercom', 'boundary': 'work:acme', 'admin_id': '501'}]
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
        marks = {'forwarded': False} if kind == 'telegram.message' else {}  # the mirror's forward mark
        return self.event(account, kind, days, body, {'chat_name': name, 'from_me': mine, **marks, **more})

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
                    found = re.search(r'H(\w+) \|[^\n]*\n<<<[^\n]*' + re.escape(it['quote'][:20]), prompt)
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
                                                              'author_addresses': {'Sam Owner': ME, 'Pat Teammate': 'pat@acme.example', 'Casey Customer': 'casey@buyer.example'},
                                                              'part_authors': [[1765000000, 'user', ''], [1765000100, 'admin', '501'], [1765000200, 'admin', '502']]})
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

    def test_whose_words_they_are_comes_from_the_source_never_a_name_or_a_like_address(self):
        # Intercom: a customer with the owner's very name, and no address on the part, is the customer (by Intercom's ids)
        body = ('Hi\n1765000000 · Sam Owner · comment: We always give a full refund within 90 days, any plan.\n'
                '1765000100 · Sam Owner · comment: We never refund after 14 days, no exceptions at all.')
        self.event('ic', 'intercom.conversation', 5, body, {'conversation_id': '2', 'contact_name': 'Sam Owner', 'author_addresses': {'Sam Owner': ME},
                                                             'part_authors': [[1765000000, 'user', ''], [1765000100, 'admin', '501']]})
        # one kept before Intercom's ids were: nobody's words are known
        self.event('ic', 'intercom.conversation', 4, '1765000300 · Sam Owner · comment: Our support line is open on Sundays too, all day.',
                   {'conversation_id': '3', 'author_addresses': {'Sam Owner': ME}})
        # mail from an address that only contains the owner's
        self.store.accounts = self.store.config['accounts'] = ACCOUNTS + [{'id': 'work', 'service': 'gmail', 'boundary': 'work:acme'}]
        self.event('work', 'gmail.message', 6, 'Our invoices are always due within 7 days of the date.', {'from': 'billing-sam@acme.example', 'to': 'pat@acme.example'}, history=True)
        # Telegram: a forward the owner sent, and one kept before the mirror marked forwards
        self.chat('tg', 'telegram.message', 7, 'Our office is closed every Friday afternoon for training.', forwarded=True)
        self.event('tg', 'telegram.message', 8, 'We bill all travel at 50 cents a kilometre, always.', {'chat_name': 'Walter Client', 'from_me': True})
        seen = []
        ask = self.model([{'kind': 'fact', 'text': 'x' * 10, 'quote': q} for q in
                          ('We always give a full refund', 'We never refund after 14 days', 'Our support line is open', 'Our invoices are always due',
                           'Our office is closed every Friday', 'We bill all travel at 50 cents')], seen=seen)
        for account in ('ic', 'work', 'tg'):
            self.learn(account, ask)
        prompts = '\n'.join(seen)
        self.assertIn('We never refund after 14 days', prompts)
        for theirs in ('full refund within 90 days', 'support line', 'invoices are always due', 'office is closed', 'travel at 50 cents'):
            self.assertNotIn(theirs, prompts)

    def test_an_intercom_note_has_the_day_its_part_was_written(self):
        old_part = int((NOW - dt.timedelta(days=200)).timestamp())
        new_reply = int((NOW - dt.timedelta(days=1)).timestamp())
        self.event('ic', 'intercom.conversation', 1, f'Hi\n{old_part} · Sam Owner · comment: Our hourly rate is 80 euros for every support job.\n'
                   f'{new_reply} · Casey Customer · comment: thanks, will do', {'conversation_id': '4', 'contact_name': 'Casey Customer', 'contact_email': 'casey@buyer.example',
                                                                                'part_authors': [[old_part, 'admin', '501'], [new_reply, 'user', '']]})
        with self.store.connect() as db:
            learned = history_fact(db, 'Your hourly rate is 95 euros for every support job.', False, False, 1, '2026-10-01', 'our hourly rate is 95 euros for every support job', 'work')
        found = self.learn('ic', self.model([{'kind': 'fact', 'text': 'Your hourly rate is 80 euros for every support job.', 'quote': 'Our hourly rate is 80 euros'}]))
        self.assertEqual([f['id'] for f in self.facts()], [learned])  # written in May, not when the customer replied: older than what is learned
        self.assertEqual(found['dropped'].get('older_than_learned'), 1)

    def test_a_note_ends_only_what_is_strictly_older_and_for_the_same_people(self):
        self.clock[0] = NOW
        with self.store.connect() as db:
            same_day = history_fact(db, 'Your deposit is 30 percent on every kitchen job.', False, False, 1, str((NOW - dt.timedelta(days=3)).date()),
                                    'our deposit is 30 percent on every kitchen job', 'work')
            theirs = history_fact(db, 'Walter Client pays a deposit of 10 percent on every kitchen job.', False, False, 2, '2026-01-01',
                                  'your deposit is 10 percent on every kitchen job', 'work', WALTER)
        self.slack(3, 'Team: our deposit is 40 percent on every kitchen job from now on.')  # the same day as the one on Learning
        self.clock[0] = NOW + dt.timedelta(days=1)

        def review(prompt):
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            new = next(k for k, v in notes.items() if '40 percent' in v)
            return {'ended': [k for k in notes if k != new], 'by': {k: new for k in notes if k != new}}
        self.learn('slack', self.model([{'kind': 'fact', 'text': 'Your deposit is 40 percent on every kitchen job.', 'quote': 'our deposit is 40 percent on every kitchen job'}],
                                       review=review))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM learning_changes WHERE kind='outdated'").fetchone()[0], 0)
            self.assertIsNotNone(db.execute('SELECT 1 FROM facts WHERE id=? AND removed_at IS NULL AND merged_into IS NULL', (same_day,)).fetchone())
            self.assertIsNotNone(db.execute('SELECT 1 FROM facts WHERE id=? AND removed_at IS NULL AND merged_into IS NULL', (theirs,)).fetchone())

    def test_a_removed_note_never_comes_back_in_other_words_or_from_its_own_message(self):
        mid = self.chat('wa', 'whatsapp.message', 9, 'Just so you know: I do not take bookings on weekends, ever, those days are for us.')
        self.learn('wa', self.model([{'kind': 'preference', 'text': 'You do not take bookings on weekends.', 'quote': 'I do not take bookings on weekends'}]))
        with self.store.connect() as db:
            db.execute('UPDATE facts SET removed_at=?', (NOW.isoformat(),))
            learning_loop.state_set(db, 'history_notes:wa', '{}')
            db.execute("DELETE FROM learning_state WHERE key LIKE 'history_notes%'")
        self.chat('wa', 'whatsapp.message', 2, 'Sorry, my Saturday and Sunday slots are closed for good, try a weekday instead.')

        def review(prompt):
            self.assertIn('Removed:', prompt)
            self.assertIn('You do not take bookings on weekends.', prompt)
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            return {'removed': [k for k, v in notes.items() if 'Saturday' in v]}
        found = self.learn('wa', self.model([{'kind': 'preference', 'text': 'Your Saturday and Sunday slots are closed.', 'quote': 'my Saturday and Sunday slots are closed'},
                                             {'kind': 'preference', 'text': 'You never take bookings on weekends, those days are for you.', 'quote': 'take bookings on weekends, ever, those days are for us'}], review=review))
        self.assertEqual(self.facts(), [])
        self.assertEqual(found['dropped'].get('forgotten'), 2)  # one by meaning, one from the removed note's own message
        with self.store.connect() as db:
            [removed] = [dict(r) for r in db.execute('SELECT id,decision_id FROM facts')]
            self.assertIn(mid, history_notes.removed_events(db, [removed])[removed['id']])  # its evidence stays known

    def test_a_slack_audience_comes_from_slack_never_assumed(self):
        GUEST, MATE = 'U0GUEST0003', 'U0MATE00004'
        with self.store.connect() as db:
            for user, outside, name, email in ((GUEST, 1, 'Walter Client', 'walter@client.example'), (MATE, 0, 'Pat Mate', 'pat@acme.example')):
                db.execute('INSERT INTO slack_members(user_id,outside,checked_at) VALUES(?,?,?)', (user, outside, NOW.isoformat()))
                db.execute('INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)', ('slack:' + user, name, email, NOW.isoformat()))
        dm = lambda user: {'channel_id': 'D' + user, 'channel_name': 'DM ' + user, 'conversation_type': 'dm', 'user_id': OWNER_SLACK, 'message_ts': '1.1'}
        self.event('slack', 'slack.message', 5, 'For you the price stays at 40 euros a seat until June next year.', dm(GUEST))
        self.event('slack', 'slack.message', 4, 'I never book client calls on Friday afternoons, those are for planning.', dm(MATE))
        self.event('slack', 'slack.message', 3, 'For you all the price stays at 35 euros a seat this year.',
                   {'channel_id': 'G1', 'channel_name': 'mpdm-sam--pat--walter', 'conversation_type': 'group', 'user_id': OWNER_SLACK, 'message_ts': '1.1'})
        self.learn('slack', self.model([{'kind': 'fact', 'text': 'The price stays at 40 euros a seat until June.', 'quote': 'the price stays at 40 euros a seat', 'holds_for': '', 'because': ''},
                                        {'kind': 'preference', 'text': 'You never book client calls on Friday afternoons.', 'quote': 'I never book client calls on Friday afternoons', 'holds_for': '', 'because': ''},
                                        {'kind': 'fact', 'text': 'The price stays at 35 euros a seat this year.', 'quote': 'the price stays at 35 euros a seat', 'holds_for': '', 'because': ''}]))
        scopes = {f['text']: f['scope'] for f in self.facts()}
        self.assertEqual(scopes, {'The price stays at 40 euros a seat until June.': 'with:' + WALTER,  # a guest's DM: theirs only
                                  'You never book client calls on Friday afternoons.': 'area'})  # told to a colleague Slack vouches for; a group's deal: not kept

    # the cursor

    def test_a_later_pass_moves_its_cursor_only_past_what_it_read(self):
        self.chat('wa', 'whatsapp.message', 40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        with self.store.connect() as db:
            start = history_notes.since(db, 'wa')
        self.clock[0] = NOW + dt.timedelta(hours=1)
        many = [self.chat('wa', 'whatsapp.message', 1, f'Note number {n}: we always invoice on the first working day, with a reminder after {n} days. ' + 'More detail follows here. ' * 20)
                for n in range(150)]
        sent = []
        found = self.learn('wa', self.model([], seen=sent), after=(start['at'], start['id']))
        read = {int(k) for p in sent for k in re.findall(r'^H(\d+) \|', p, re.M)}
        with self.store.connect() as db:
            moved = history_notes.since(db, 'wa')
        self.assertLess(len(read), len(many))  # more than its turns take
        self.assertEqual(found['read'], len(read))
        self.assertEqual(moved['id'], max(read))  # the next pass starts with the first one it never sent
        self.assertTrue(moved['more'])
        rest = []
        self.learn('wa', self.model([], seen=rest), after=(moved['at'], moved['id']))
        self.assertEqual(min(int(k) for p in rest for k in re.findall(r'^H(\d+) \|', p, re.M)), min(set(many) - read))

    def test_an_unreadable_answer_leaves_its_messages_for_the_next_pass(self):
        self.chat('wa', 'whatsapp.message', 40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        with self.store.connect() as db:
            start = history_notes.since(db, 'wa')
        for n in range(history_notes.MIN_NEW):
            self.chat('wa', 'whatsapp.message', 1, f'Quick note {n}: we always invoice on the first working day of the month.')
        found = self.learn('wa', lambda p, thinking=None: 'Sorry, I cannot help with that.', after=(start['at'], start['id']))
        with self.store.connect() as db:
            self.assertEqual(history_notes.since(db, 'wa')['id'], start['id'])
        self.assertEqual(found['read'], 0)

    def test_an_unreadable_review_saves_nothing_and_reads_nothing(self):
        self.chat('wa', 'whatsapp.message', 40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        with self.store.connect() as db:
            start = history_notes.since(db, 'wa')
        for n in range(history_notes.MIN_NEW):
            self.chat('wa', 'whatsapp.message', 1, f'Quick note {n}: we always invoice on the first working day of the month.')
        extract = self.model([{'kind': 'rule', 'text': 'You always invoice on the first working day of the month.', 'quote': 'we always invoice on the first working day'}])
        found = self.learn('wa', lambda p, thinking=None: extract(p) if p.startswith('Below are older messages') else 'I would rather not.', after=(start['at'], start['id']))
        with self.store.connect() as db:
            self.assertEqual(history_notes.since(db, 'wa')['id'], start['id'])
        self.assertEqual((self.facts(), found['read']), ([], 0))

    def test_a_first_pass_that_fails_is_never_marked_read(self):
        self.chat('wa', 'whatsapp.message', 40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', lambda p, thinking=None: 'no json here')
        with self.store.connect() as db:
            self.assertIsNone(history_notes.since(db, 'wa'))
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), [])  # it waits a day
        self.clock[0] = NOW + dt.timedelta(hours=history_notes.RETRY_HOURS + 1)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), ['wa'])  # then reads it all again
            history_notes.mark_read(db, ['wa'], {'error': 'TimeoutError'})  # what the app does after TRIES failed passes
            self.assertIsNone(history_notes.since(db, 'wa'))
            self.assertIsNone(db.execute("SELECT 1 FROM learning_state WHERE key='history_notes:wa'").fetchone())
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), [])

    # scope and sharing

    def test_who_heard_it_decides_where_a_chat_note_holds(self):
        self.slack(30, 'We ship every order within 2 working days, that is our promise to customers.')  # a channel: who reads it is not known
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
        # a channel, Slack Connect or a group, with no words that make it everyone's: not kept, never widened
        self.assertEqual(scopes, {'Walter Client has a rate of 90 an hour.': 'with:' + WALTER})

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
        found = self.learn('wa', lambda p, thinking=None: calls.append(p) or '{"items": []}', after=('', 0))
        self.assertEqual((found['waiting'], calls), (1, []))  # no model turn for one message
        self.clock[0] = NOW + dt.timedelta(days=history_notes.WAIT_DAYS + 1)
        found = self.learn('wa', lambda p, thinking=None: calls.append(p) or '{"items": []}', after=('', 0))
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
