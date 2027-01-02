"""Notes from the owner's own messages on every channel (machine/learning/history_notes.py): Slack, WhatsApp, Telegram, Signal, LinkedIn,
X and Teams go through the same pass as email (Intercom not yet), from what is already stored (no source is asked anything).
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
from machine.search import embeddings  # noqa: E402
from machine.learning import said_numbers
from machine.learning import history_notes  # noqa: E402
from connectors import teams as teams_source  # noqa: E402
from machine.sources import signal_chats as signal_source, slack as slack_source, telegram as telegram_source, whatsapp as whatsapp_source  # noqa: E402
from machine.sources import chat_groups  # noqa: E402
from machine.app import history_notes as history_notes_app  # noqa: E402
from machine.learning import loop as learning_loop  # noqa: E402
from machine.learning import team_learnings  # noqa: E402
from machine.store import history as history_store  # noqa: E402
from machine.store.facts import history_fact  # noqa: E402

NOW = dt.datetime(2026, 12, 10, 12, tzinfo=dt.timezone.utc)
ME = 'sam@acme.example'
OWNER_SLACK = 'U0OWNER001'
DANA_SLACK = 'U0DANA0002'
MATE_SLACK = 'U0MATE0005'  # a colleague the company's own Slack vouches for (slack_members)
OWNER_TEAMS = '8f2c-owner'
ACCOUNTS = [{'id': 'slack', 'service': 'slack', 'user_id': OWNER_SLACK, 'boundary': 'work:acme'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal'},
            {'id': 'tg', 'service': 'telegram', 'boundary': 'personal'},
            {'id': 'sig', 'service': 'signal', 'boundary': 'personal'},
            {'id': 'li', 'service': 'linkedin', 'boundary': 'work:acme'},
            {'id': 'x', 'service': 'x', 'boundary': 'work:acme'},
            {'id': 'teams', 'service': 'teams', 'boundary': 'work:acme'},
            {'id': 'ic', 'service': 'intercom', 'boundary': 'work:acme'}]
CONFIG = {'accounts': ACCOUNTS, 'owner_name': 'Sam Owner', 'history_notes_channels': True}
WALTER = 'email:walter@client.example'


ALL_RIGHT = json.dumps({f'N{n}': {'private': 'no', 'right': True} for n in range(1, 60)})  # CHECK's answer: nothing wrong, nothing private


class Channels(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite', protect=getattr(self, 'protect', False))  # message protection, on every real Machine: the Sealed classes run the same cases with it
        self.store.config = CONFIG
        self.store.accounts = ACCOUNTS
        self.clock = [NOW]
        started = patch_everywhere(a, 'now', lambda: self.clock[0].isoformat())
        started.start()
        self.addCleanup(started.stop)
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','Walter Client',1,0,'{}')", (WALTER,))
            db.execute("INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)", ('slack:' + DANA_SLACK, 'Dana Lee', None, NOW.isoformat()))
            db.execute("INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)", ('slack:' + MATE_SLACK, 'Pat Mate', 'pat@acme.example', NOW.isoformat()))
            db.execute('INSERT INTO slack_members(user_id,outside,checked_at) VALUES(?,0,?)', (MATE_SLACK, NOW.isoformat()))
        self.n = 0

    def event(self, account, kind, days, body, meta, history=False, title=''):
        self.n += 1
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f's{self.n}', 'kind': kind, 'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(),
                                              'title': title or body[:60], 'body': body, 'metadata': meta, 'deleted': False}], history=history)
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, f's{self.n}')).fetchone()[0]

    def slack(self, days, body, mine=True, channel=None, connect=False, user=None, history=False):
        """A Slack message as the Slack source stores it: by default a DM with a colleague Slack vouches for (MATE_SLACK),
        else in a channel."""
        where = {'channel_id': 'C1', 'channel_name': channel, 'conversation_type': 'channel'} if channel else \
            {'channel_id': 'D' + MATE_SLACK, 'channel_name': 'DM ' + MATE_SLACK, 'conversation_type': 'dm'}
        meta = {**where, 'user_id': user or (OWNER_SLACK if mine else DANA_SLACK), 'message_ts': '1.1', 'thread_ts': '1.1', **({'slack_connect': True} if connect else {})}
        return self.event('slack', 'slack.message', days, body, meta, history)

    def teams(self, days, html, members, kind='group', name='Pricing', edited=None):
        """A Teams chat message of the owner's through the connector itself (connectors/teams.py message_event), as
        Graph gives it. members: {user id: (name, email)}, the chat's members list."""
        self.n += 1
        raw = {'id': str(1700000000000 + self.n), 'messageType': 'message', 'createdDateTime': (NOW - dt.timedelta(days=days)).isoformat().replace('+00:00', 'Z'),
               'from': {'user': {'id': OWNER_TEAMS, 'displayName': 'Sam Owner'}}, 'body': {'contentType': 'html', 'content': html},
               'attachments': [], 'mentions': [], **({'lastEditedDateTime': (NOW - dt.timedelta(days=edited)).isoformat().replace('+00:00', 'Z')} if edited else {})}
        event = teams_source.message_event({'id': 'teams'}, {'id': '19:chat@thread.v2', 'kind': kind, 'name': name}, raw,
                                           {OWNER_TEAMS: ('Sam Owner', ME), **members}, OWNER_TEAMS)
        self.store.commit_page('teams', {}, [event])

    def chat(self, account, kind, days, body, mine=True, name='Walter Client', **more):
        marks = {'forwarded': False} if kind == 'telegram.message' else {'display_text': False} if kind == 'whatsapp.message' else {}  # the mirror's forward mark; typed text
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
            if prompt.startswith('Each note below was made'):  # the check of who does what: nothing wrong
                return json.dumps({f'N{n}': {'private': False, 'right': True} for n in range(1, 60)})
            if prompt.startswith('Below are older messages'):
                out = []
                for it in items:
                    found = re.search(r'H(\w+) \|[^\n]*\n<<<[^\n]*' + re.escape(it['quote'][:20]), prompt)
                    if found:
                        out.append({'message': 'H' + found.group(1), 'area': 'work', 'topic': 'work', 'lasts': 'lasting', 'holds_for': 'everyone', 'because': it['quote'], 'is_about': 'them', **it})
                return json.dumps({'items': out})
            return json.dumps({'rules': [], 'ended': [], 'removed': [], **(review(prompt) if review else {})})  # each note as it is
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

    def test_a_teams_reply_reads_the_owners_own_words_only(self):
        # a reply that quotes a client's message, in a one-to-one chat with a colleague: only the owner's own words go to the model
        self.teams(15, '<blockquote itemscope="" itemtype="http://schema.skype.com/Reply" itemid="1699999999999">'
                       '<strong itemprop="mri" itemid="8:orgid:u-pat">Pat Mate</strong><span itemprop="time" itemid="1699999999999"></span>'
                       '<p itemprop="preview">Casey says their old vendor gave them 30 percent off every renewal.</p></blockquote>'
                       '<p>We never discount annual plans by more than 15 percent, for anyone.</p>', {'u-pat': ('Pat Mate', 'pat@acme.example')}, kind='oneOnOne', name='Pat Mate')
        seen = []
        ask = self.model([{'kind': 'rule', 'text': 'You never discount annual plans by more than 15 percent.', 'quote': 'We never discount annual plans by more than 15 percent'},
                          {'kind': 'fact', 'text': 'Their old vendor gave 30 percent off every renewal.', 'quote': 'gave them 30 percent off every renewal'}], seen=seen)
        self.learn('teams', ask)
        self.assertNotIn('30 percent off', '\n'.join(seen))  # the message the reply quotes
        self.assertEqual([(f['source'], f['scope']) for f in self.facts()], [('history:teams', 'area')])  # told to one colleague: how the owner works

    def test_intercom_is_not_read_yet(self):
        # its replies' own words are not yet told apart from what they quote
        self.event('ic', 'intercom.conversation', 4, 'Casey: <blockquote>We always refund within 90 days.</blockquote> Sam Owner: Our support line is open on Sundays too, all day.',
                   {'conversation_id': '3', 'contact_email': 'casey@buyer.example', 'own_parts': [{'id': '1', 'at': 1765000300, 'text': 'Our support line is open on Sundays too.'}]})
        self.assertNotIn('intercom.conversation', history_notes.READS)
        seen = []
        self.learn('ic', self.model([{'kind': 'fact', 'text': 'Your support line is open on Sundays.', 'quote': 'Our support line is open on Sundays'}], seen=seen))
        self.assertEqual((seen, self.facts()), ([], []))

    def test_a_teams_group_never_makes_a_rule_for_everyone_however_well_its_members_are_known(self):
        colleagues = {'u-pat': ('Pat Mate', 'pat@acme.example'), 'u-mo': ('Mo Ops', 'mo@acme.example')}
        self.teams(6, '<p>For your team the rate is 90 euros an hour on every project this year.</p>', colleagues, name='Project Lark')
        self.teams(5, '<p>Pat, the weekly supplier order is yours from now on, every Friday.</p>', colleagues, name='Ops')
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:pat@acme.example','person','Pat Mate',1,0,'{}')")
        self.learn('teams', self.model([{'kind': 'fact', 'text': 'Your team rate is 90 euros an hour on every project.', 'quote': 'the rate is 90 euros an hour on every project'},
                                        {'kind': 'responsibility', 'text': "Pat handles the weekly supplier order every Friday.", 'quote': 'Pat, the weekly supplier order is yours from now on, every Friday',
                                         'holds_for': 'Pat Mate', 'does_it': 'Pat'}]))
        self.assertEqual([(f['text'][:3], f['scope']) for f in self.facts()], [('Pat', 'with:email:pat@acme.example')])  # a group's terms: not kept; a named duty: theirs

    def test_a_slack_channel_is_never_everyones_as_its_member_list_is_todays(self):
        people = {'U0PAT00011': ('Pat Mate', 'pat@acme.example', 0), 'U0MO000012': ('Mo Ops', 'mo@acme.example', 0),
                  'U0GUEST013': ('Gus Guest', 'gus@acme.example', 1), 'U0WALT0014': ('Walter Client', 'walter@client.example', 0),
                  'U0NOMAIL15': ('Ned Nomail', None, 0)}
        with self.store.connect() as db:
            for user, (name, email, outside) in people.items():
                db.execute('INSERT INTO slack_members(user_id,outside,checked_at) VALUES(?,?,?)', (user, outside, NOW.isoformat()))
                db.execute('INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)', ('slack:' + user, name, email, NOW.isoformat()))
            for channel, members in (('C10', ['U0PAT00011', 'U0MO000012']), ('C11', ['U0PAT00011', 'U0GUEST013']), ('C12', ['U0PAT00011', 'U0WALT0014']),
                                     ('C13', ['U0PAT00011', 'U0NOMAIL15']), ('C15', ['U0PAT00011', 'U0MO000012'])):
                chat_groups.save(db, 'slack', channel, NOW.isoformat(), members=[{'identifier': 'slack:' + m} for m in members])
        rules = {'C10': 'We do not take any order under 20 guests', 'C11': 'Every tasting is booked through Mo first', 'C12': 'Our menus always list allergens per dish',
                 'C13': 'Deliveries never leave before seven in the morning', 'C14': 'Leftover food always goes to the shelter', 'C15': 'Quotes are always sent within two days'}
        for n, (channel, rule) in enumerate(rules.items()):
            self.event('slack', 'slack.message', 10 - n, rule + ', that is how we work.',
                       {'channel_id': channel, 'channel_name': 'bookings', 'conversation_type': 'channel', 'user_id': OWNER_SLACK, 'message_ts': f'{n}.1'})
        with self.store.connect() as db:  # as the Slack source lists its conversations: C15 is shared with another company
            db.execute('UPDATE checkpoints SET state=? WHERE account_id=?', (json.dumps({'channels': [{'id': 'C15', 'external': True}]}), 'slack'))
        self.learn('slack', self.model([{'kind': 'rule', 'text': 'Your rule: ' + r + '.', 'quote': r} for r in rules.values()]))
        # who was in a channel when the message was sent is not known (its member list is today's: a guest may have left
        # since), so no channel makes a rule for everyone, not even one whose members today are all the company's own
        self.assertEqual(self.facts(), [])

    def test_a_teams_chat_with_someone_unknown_is_never_everyones(self):
        self.teams(5, '<p>Our hourly rate for site visits is 120 euros, travel included.</p>',
                   {'u-pat': ('Pat Mate', 'pat@acme.example'), 'u-guest': ('Walter (Guest)', '')})  # a guest Graph gives no address for
        self.teams(4, '<p>Our hourly rate for remote support is 80 euros, billed per quarter hour.</p>',
                   {'u-pat': ('Pat Mate', 'pat@acme.example'), 'u-walter': ('Walter Client', 'walter@client.example')})  # a client in the chat
        self.learn('teams', self.model([{'kind': 'fact', 'text': 'Your hourly rate for site visits is 120 euros.', 'quote': 'Our hourly rate for site visits is 120 euros'},
                                        {'kind': 'fact', 'text': 'Your hourly rate for remote support is 80 euros.', 'quote': 'Our hourly rate for remote support is 80 euros'}]))
        self.assertEqual([f['scope'] for f in self.facts() if f['scope'] == 'area'], [])  # a mixed or unknown audience: never everyone's

    def test_whose_words_they_are_comes_from_the_source_never_a_name_or_a_like_address(self):
        # mail the mailbox doesn't have as sent: from an address that only contains the owner's, and one with their very own address
        self.store.accounts = self.store.config['accounts'] = ACCOUNTS + [{'id': 'work', 'service': 'gmail', 'boundary': 'work:acme'}]
        self.event('work', 'gmail.message', 6, 'Our invoices are always due within 7 days of the date.', {'from': 'billing-sam@acme.example', 'to': 'pat@acme.example', 'labels': ['INBOX']}, history=True)
        self.event('work', 'gmail.message', 6, 'Our late fee is always 5 percent a month on any invoice.', {'from': f'Sam Owner <{ME}>', 'to': 'pat@acme.example', 'labels': ['INBOX']}, history=True)
        self.event('work', 'gmail.message', 5, 'We never refund after 14 days, no exceptions at all.', {'from': ME, 'to': 'pat@acme.example', 'labels': ['SENT']}, history=True)
        # Telegram: a forward the owner sent, and one kept before the mirror marked forwards
        self.chat('tg', 'telegram.message', 7, 'Our office is closed every Friday afternoon for training.', forwarded=True)
        self.event('tg', 'telegram.message', 8, 'We bill all travel at 50 cents a kilometre, always.', {'chat_name': 'Walter Client', 'from_me': True})
        # Teams: kept before replies were told apart from what they quote
        self.event('teams', 'teams.message', 9, 'Pat Mate\nWe pay suppliers within 45 days.\nOur parking spots are for visitors only.',
                   {'chat_name': 'Ops', 'chat_kind': 'group', 'from_me': True, 'to': ['pat@acme.example']})
        seen = []
        ask = self.model([{'kind': 'fact', 'text': 'x' * 10, 'quote': q} for q in
                          ('We never refund after 14 days', 'Our invoices are always due',
                           'Our late fee is always 5 percent', 'Our office is closed every Friday', 'We bill all travel at 50 cents', 'Our parking spots')], seen=seen)
        for account in ('work', 'tg', 'teams'):
            self.learn(account, ask)
        prompts = '\n'.join(seen)
        self.assertIn('We never refund after 14 days', prompts)
        for theirs in ('invoices are always due', 'late fee', 'office is closed', 'travel at 50 cents', 'parking spots'):
            self.assertNotIn(theirs, prompts)

    def test_a_clients_older_terms_on_another_connection_never_stand_next_to_newer_ones(self):
        GUEST = 'U0WALTER06'
        with self.store.connect() as db:
            db.execute('INSERT INTO slack_members(user_id,outside,checked_at) VALUES(?,1,?)', (GUEST, NOW.isoformat()))
            db.execute('INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)', ('slack:' + GUEST, 'Walter Client', 'walter@client.example', NOW.isoformat()))
        self.event('slack', 'slack.message', 10, 'From next month your rate is 50 euros an hour for all design work.',
                   {'channel_id': 'D' + GUEST, 'channel_name': 'DM ' + GUEST, 'conversation_type': 'dm', 'user_id': OWNER_SLACK, 'message_ts': '1.1'})
        self.learn('slack', self.model([{'kind': 'fact', 'text': 'Walter Client pays 50 euros an hour for all design work.', 'quote': 'your rate is 50 euros an hour for all design work',
                                         'holds_for': 'Walter Client'}]))
        [current] = self.facts()
        self.assertEqual(current['scope'], 'with:' + WALTER)
        self.chat('wa', 'whatsapp.message', 200, 'As agreed, your rate is 40 euros an hour for all design work this year.', history=True)  # older, on WhatsApp
        seen = []
        found = self.learn('wa', self.model([{'kind': 'fact', 'text': 'Walter Client pays 40 euros an hour for all design work.', 'quote': 'your rate is 40 euros an hour for all design work',
                                              'holds_for': 'Walter Client'}], seen=seen))
        self.assertEqual([f['id'] for f in self.facts()], [current['id']])  # the newer from Slack holds; the older WhatsApp one is not saved next to it
        self.assertEqual(found['dropped'].get('older_than_learned'), 1)

    def test_a_reviewer_sees_what_holds_with_that_client_from_any_connection(self):
        with self.store.connect() as db:
            learned = history_fact(db, 'Walter Client always gets invoices on the 1st of the month.', False, False, 9001,'2026-06-01',
                                   'we always send your invoice on the 1st of the month', 'work', WALTER)
        self.chat('wa', 'whatsapp.message', 3, 'From now on we send your invoices at the end of each month instead.')
        self.clock[0] = NOW + dt.timedelta(days=1)  # a later day than the note on Learning was made
        seen = []

        def review(prompt):
            seen.append(prompt)
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            new = next(k for k, v in notes.items() if 'end of each month' in v)
            on = next(k for k, v in notes.items() if '1st of the month' in v)
            return {'ended': [on], 'by': {on: new}}
        self.learn('wa', self.model([{'kind': 'fact', 'text': 'Walter Client gets invoices at the end of each month.', 'quote': 'we send your invoices at the end of each month',
                                      'holds_for': 'Walter Client'}], review=review))
        self.assertIn('for Walter Client, on Learning, 2026-06-01', seen[0])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT merged_into FROM facts WHERE id=?', (learned,)).fetchone()[0], f'outdated:{learned}')

    def test_a_newer_rate_the_review_turns_down_ends_nothing_even_when_its_message_gives_another_note(self):
        with self.store.connect() as db:
            rate = history_fact(db, 'Walter Client pays 50 euros an hour for all design work.', False, False, 9001,'2026-06-01',
                                'your rate is 50 euros an hour for all design work', 'work', WALTER)
        self.chat('wa', 'whatsapp.message', 3, 'From now on your rate is 60 euros an hour for all design work, and please send every invoice as a PDF.')
        self.clock[0] = NOW + dt.timedelta(days=1)

        def review(prompt):
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            return {'removed': [k for k, v in notes.items() if '60 euros' in v]}  # the owner took that rate off Learning before
        self.learn('wa', self.model([{'kind': 'fact', 'text': 'Walter Client pays 60 euros an hour for all design work.', 'quote': 'your rate is 60 euros an hour for all design work',
                                      'holds_for': 'Walter Client'},
                                     {'kind': 'preference', 'text': 'Walter Client wants every invoice as a PDF.', 'quote': 'please send every invoice as a PDF', 'holds_for': 'Walter Client'}],
                                    review=review))
        self.assertEqual(sorted(f['text'] for f in self.facts()), ['Walter Client pays 50 euros an hour for all design work.', 'Walter Client wants every invoice as a PDF.'])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM learning_changes WHERE kind='outdated'").fetchone()[0], 0)  # only the rate it said itself ends the old one
            self.assertIsNotNone(db.execute('SELECT 1 FROM facts WHERE id=? AND merged_into IS NULL', (rate,)).fetchone())

    def test_a_note_ends_only_what_is_strictly_older_and_for_the_same_people(self):
        self.clock[0] = NOW
        with self.store.connect() as db:
            same_day = history_fact(db, 'Your deposit is 30 percent on every kitchen job.', False, False, 9001,str((NOW - dt.timedelta(days=3)).date()),
                                    'our deposit is 30 percent on every kitchen job', 'work')
            theirs = history_fact(db, 'Walter Client pays a deposit of 10 percent on every kitchen job.', False, False, 9002,'2026-01-01',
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

    def test_a_rule_removed_long_ago_is_still_checked_by_meaning(self):
        self.store.config = {**CONFIG, 'embeddings': {'url': 'http://127.0.0.1:9/', 'model': 'test-embed', 'dims': 3}}
        with self.store.connect() as db:
            embeddings.ensure(db)
            weekend = history_fact(db, 'You do not take bookings on weekends.', False, True, 1, '2025-03-01', 'I do not take bookings on weekends', 'personal')
            db.execute('INSERT INTO fact_vectors(fact_id,model,vector) VALUES(?,?,?)', (weekend, 'test-embed:3', embeddings.pack([0.0, 0.0, 1.0])))
            others = []
            for n in range(history_notes.REMOVED_SHOWN + 10):  # removed since, on other things
                others.append(history_fact(db, f'You keep receipts number {n} for tax filing.', False, False, 100 + n, '2026-01-01', f'receipts number {n}', 'personal'))
                db.execute('INSERT INTO fact_vectors(fact_id,model,vector) VALUES(?,?,?)', (others[-1], 'test-embed:3', embeddings.pack([1.0, 0.0, 0.0])))
        self.clock[0] = NOW - dt.timedelta(days=300)
        self.store.forget_fact(weekend)  # the owner's Remove, long ago: its vector leaves ordinary search
        self.clock[0] = NOW - dt.timedelta(days=1)
        for f in others:
            self.store.forget_fact(f)
        self.clock[0] = NOW
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM fact_vectors WHERE fact_id=?', (weekend,)).fetchone())  # never found by a search again
        mid = self.chat('wa', 'whatsapp.message', 2, 'Sorry, my Saturday and Sunday slots are closed for good, try a weekday instead.')
        with self.store.connect() as db:
            version = db.execute('SELECT version FROM events WHERE id=?', (mid,)).fetchone()[0]
            db.execute('INSERT INTO event_vectors(event_id,version,model,dims,vector) VALUES(?,?,?,?,?)', (mid, version, 'test-embed', 3, embeddings.pack([0.0, 0.1, 0.99])))

        shown = []

        def review(prompt):
            shown.append(prompt)
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            return {'removed': [k for k, v in notes.items() if 'Saturday' in v]} if 'You do not take bookings on weekends.' in prompt else {}
        found = self.learn('wa', self.model([{'kind': 'preference', 'text': 'Your Saturday and Sunday slots are closed.', 'quote': 'my Saturday and Sunday slots are closed',
                                              'area': 'personal'}], review=review))
        self.assertIn('You do not take bookings on weekends.', shown[0])  # removed long ago, yet the closest in meaning: in the review turn
        self.assertEqual(self.facts(), [])
        self.assertEqual(found['dropped'].get('forgotten'), 1)

    def test_a_rule_removed_long_ago_is_checked_without_embeddings_too(self):
        self.assertNotIn('embeddings', self.store.config)  # embeddings off: no vector anywhere
        with self.store.connect() as db:
            weekend = history_fact(db, 'You do not take bookings on weekends.', False, True, 9001, '2025-03-01', 'I do not take bookings on weekends', 'personal')
            others = [history_fact(db, f'You keep receipts number {n} for tax filing.', False, False, 9100 + n, '2026-01-01', f'receipts number {n}', 'personal')
                      for n in range(2 * history_notes.REMOVED_SHOWN + 5)]  # removed since, on other things: three checks' worth
        self.clock[0] = NOW - dt.timedelta(days=300)
        self.store.forget_fact(weekend)  # the owner's Remove, long ago: the oldest of all, and no word in common
        self.clock[0] = NOW - dt.timedelta(days=1)
        for f in others:
            self.store.forget_fact(f)
        self.clock[0] = NOW
        self.chat('wa', 'whatsapp.message', 2, 'Sorry, my Saturday and Sunday slots are closed for good, try a weekday instead.')
        shown = []

        def review(prompt):
            shown.append(prompt)
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            return {'removed': [k for k, v in notes.items() if 'Saturday' in v]} if 'You do not take bookings on weekends.' in prompt else {}
        found = self.learn('wa', self.model([{'kind': 'preference', 'text': 'Your Saturday and Sunday slots are closed.', 'quote': 'my Saturday and Sunday slots are closed',
                                              'area': 'personal'}], review=review))
        self.assertEqual((self.facts(), found['dropped'].get('forgotten')), ([], 1))
        self.assertEqual(sum(p.count('You keep receipts number') for p in shown) + sum(p.count('bookings on weekends') for p in shown), len(others) + 1)  # each one once
        self.assertLessEqual(found['turns'], history_notes.MAX_TURNS)

    def test_whatsapp_reactions_and_display_text_are_never_the_owners_words(self):
        """Rows as wacli gives them (whatsapp_event): a reaction's DisplayText holds the message it reacts to."""
        def row(n, **raw):
            return whatsapp_source.whatsapp_event({'id': 'wa'}, {'ChatJID': '32470000001@s.whatsapp.net', 'MsgID': f'M{n}', 'FromMe': True, 'ChatName': 'Walter Client',
                                                                 'Timestamp': (NOW - dt.timedelta(days=3, minutes=n)).isoformat(), **raw})
        events = [row(1, Text='', DisplayText='Reacted 👍 to "Our rate for you is 90 an hour, no exceptions"', ReactionToID='M0', ReactionEmoji='👍'),
                  row(2, Text='', DisplayText='Reacted ❤️ to "We never work on weekends"'),  # a reaction without its marks
                  row(3, Text='', DisplayText='> Walter: our invoices are due in 60 days\nok'),  # a quoted reply wacli could not parse
                  row(4, Text='', MediaType='image'),  # a photo without a caption
                  row(5, Text='Our deposit is 30 percent on every kitchen job, paid upfront.')]
        self.assertTrue(all(e['metadata']['display_text'] for e in events[:3]))
        with self.store.connect() as db:  # the Graph knows this chat's person by their WhatsApp number
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:walter-wa','person','Walter Client',1,0,?)", (json.dumps({'identifiers': ['wa:32470000001']}),))
        self.store.commit_page('wa', {}, events)
        seen = []
        self.learn('wa', self.model([{'kind': 'fact', 'text': 'Your deposit is 30 percent on every kitchen job.', 'quote': 'Our deposit is 30 percent on every kitchen job'}], seen=seen))
        extract = next(p for p in seen if p.startswith('Below are older messages'))
        for theirs in ('90 an hour', 'weekends', '60 days', 'Sent image', 'Reacted'):
            self.assertNotIn(theirs, extract)
        self.assertEqual([f['text'] for f in self.facts()], ['Your deposit is 30 percent on every kitchen job.'])

    def test_signal_and_telegram_reactions_and_media_are_never_the_owners_words(self):
        """Rows as the Signal and Telegram mirrors give them (signal_event, telegram_event)."""
        chat = '0f0e0d0c-1b1a-2928-3736-454443424140'
        signal = [signal_source.signal_event({'id': 'sig'}, {'chat_id': chat, 'author': 'me', 'sent_at': 1000 + n, 'from_me': True, 'chat_name': 'Walter Client',
                                                             'occurred_at': (NOW - dt.timedelta(days=3, minutes=n)).isoformat(), **raw})
                  for n, raw in enumerate(({'text': '👍', 'media_type': 'reaction', 'quote_author': 'walter', 'quote_sent_at': 5},
                                           {'text': '', 'media_type': 'image'},
                                           {'text': 'I never book client calls on Fridays, that day is for admin.'}))]
        self.store.commit_page('sig', {}, signal)
        telegram = [telegram_source.telegram_event({'id': 'tg'}, {'chat_id': '4242', 'msg_id': n, 'from_me': True, 'forwarded': False, 'chat_name': 'Walter Client',
                                                                 'occurred_at': (NOW - dt.timedelta(days=3, minutes=n)).isoformat(), **raw})
                    for n, raw in enumerate(({'text': '', 'media_type': 'photo'}, {'text': 'Fridays are for admin, never client calls.'}))]
        self.store.commit_page('tg', {}, telegram)
        for account in ('sig', 'tg'):
            seen = []
            self.learn(account, self.model([], seen=seen))
            extract = next(p for p in seen if p.startswith('Below are older messages'))
            self.assertIn('Fridays', extract)
            for theirs in ('👍', 'Sent a', 'Sent image'):
                self.assertNotIn(theirs, extract)

    def test_a_slack_group_dm_is_never_everyones_however_well_its_members_are_known(self):
        with self.store.connect() as db:
            chat_groups.save(db, 'slack', 'G0GROUPDM1', NOW.isoformat(), members=[{'identifier': 'slack:' + MATE_SLACK}])  # a verified colleague only
        self.event('slack', 'slack.message', 3, 'Our day rate is 900 euros for every new project from January.',
                   {'channel_id': 'G0GROUPDM1', 'channel_name': 'mpdm-sam--pat-1', 'conversation_type': 'group', 'user_id': OWNER_SLACK,
                    'message_ts': '1.1', 'thread_ts': '1.1'})
        found = self.learn('slack', self.model([{'kind': 'fact', 'text': 'Your day rate is 900 euros for every new project.', 'quote': 'Our day rate is 900 euros for every new project'}]))
        self.assertEqual((self.facts(), found['dropped'].get('no_one_to_keep_it_to')), ([], 1))

    def test_a_clients_terms_whose_audience_is_unknown_are_dropped_never_general(self):
        self.teams(3, "<p>Ravi, you get 10 percent off every order from now on.</p>", {'u-ravi': ('Ravi Buyer', 'ravi@buyer.example')}, kind='oneOnOne', name='Ravi Buyer')
        found = self.learn('teams', self.model([{'kind': 'fact', 'text': 'Ravi Buyer gets 10 percent off every order.', 'quote': 'you get 10 percent off every order',
                                                 'does_it': 'Ravi Buyer', 'holds_for': 'Ravi Buyer'}]))
        self.assertEqual((self.facts(), found['dropped'].get('no_one_to_keep_it_to')), ([], 1))  # no Graph page for Ravi: not kept, never everyone's

    def test_an_extract_answer_with_an_unusable_note_is_a_failed_turn(self):
        self.chat('wa', 'whatsapp.message', 40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        with self.store.connect() as db:
            start = history_notes.since(db, 'wa')
        for n in range(history_notes.MIN_NEW):
            self.chat('wa', 'whatsapp.message', 1, f'Quick note {n}: we always invoice on the first working day of the month.')
        # no message, quote, kind or a message of another turn; each with a whole note from this turn beside it
        whole = '{"message": "H<key>", "kind": "rule", "text": "You invoice on the first working day.", "quote": "we always invoice on the first working day"}'
        for answer in ('{"error": "unreadable"}', '{"message": "H<key>", "kind": "rule", "text": "You invoice early."}',
                       '{"message": "H99999", "kind": "rule", "text": "You invoice early.", "quote": "we always invoice"}',
                       '{"message": "H<key>", "kind": "wish", "text": "You invoice early.", "quote": "we always invoice"}'):
            def reply(prompt, thinking=None, bad=answer):
                key = re.search(r'H(\d+) \|', prompt)
                return ('{"items": [' + whole + ', ' + bad + ']}').replace('<key>', key.group(1)) if key else '{"rules": [], "ended": [], "removed": []}'
            found = self.learn('wa', reply, after=(start['at'], start['id']))
            with self.store.connect() as db:
                self.assertEqual(len(history_notes.since(db, 'wa')['pending']), history_notes.MIN_NEW, answer)  # nothing passed unread: all of them wait
            self.assertEqual((found['read'], self.facts()), (0, []), answer)

    def test_a_turn_that_gives_all_the_notes_it_may_leaves_the_messages_it_did_not_cover_pending(self):
        self.chat('wa', 'whatsapp.message', 40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        with self.store.connect() as db:
            start = history_notes.since(db, 'wa')
        ids = [self.chat('wa', 'whatsapp.message', 1, f'Rule {n}: we always invoice on the first working day, rule {n} of the month.') for n in range(history_notes.MIN_NEW)]

        def full(prompt, thinking=None):  # as many notes as a turn may give, all from its first message
            if prompt.startswith('Each note below was made'):
                return ALL_RIGHT
            if not prompt.startswith('Below are older messages'):
                return '{"rules": [], "ended": [], "removed": []}'
            first = re.search(r'H(\d+) \|', prompt).group(1)
            return json.dumps({'items': [{'message': 'H' + first, 'kind': 'rule', 'text': f'You always invoice on the first working day, version {k}.',
                                          'quote': 'we always invoice on the first working day'} for k in range(history_notes.PER_BATCH)]})
        found = self.learn('wa', full, after=(start['at'], start['id']))
        with self.store.connect() as db:
            moved = history_notes.since(db, 'wa')
        self.assertEqual((moved['id'], moved['pending']), (ids[-1], ids[1:]))  # only the first message is read; the rest wait for the next pass
        self.assertTrue(found['more'])

    def test_a_correction_later_the_same_day_ends_the_earlier_rate(self):
        early = self.slack(3, 'Team: our hourly rate is 40 euros for every new client.')
        with self.store.connect() as db:
            day = db.execute('SELECT occurred_at FROM events WHERE id=?', (early,)).fetchone()[0][:10]
            old = history_fact(db, 'Your hourly rate is 40 euros for every new client.', False, False, early, day, 'our hourly rate is 40 euros for every new client', 'work')
        self.event('slack', 'slack.message', 3 - 1 / 24, 'Correction team: our hourly rate is 50 euros for every new client.',
                   {'channel_id': 'D' + MATE_SLACK, 'channel_name': 'DM ' + MATE_SLACK, 'conversation_type': 'dm', 'user_id': OWNER_SLACK, 'message_ts': '1.2', 'thread_ts': '1.2'})
        self.clock[0] = NOW + dt.timedelta(hours=1)  # a later pass than the one that learned the 40
        found = self.learn('slack', self.model([{'kind': 'fact', 'text': 'Your hourly rate is 50 euros for every new client.', 'quote': 'our hourly rate is 50 euros for every new client'}]))
        self.assertEqual([f['text'] for f in self.facts()], ['Your hourly rate is 50 euros for every new client.'])  # an hour later, the same day: it wins
        self.assertIsNone(found['dropped'].get('older_than_learned'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT merged_into FROM facts WHERE id=?', (old,)).fetchone()[0], f'outdated:{old}')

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
        self.assertEqual((moved['id'], set(moved['pending'])), (max(many), set(many) - read))  # past what came in, with what it never sent waiting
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
            self.assertEqual(len(history_notes.since(db, 'wa')['pending']), history_notes.MIN_NEW)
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
        # no JSON; JSON without the review's fields; fields of the wrong shape; a note that isn't there
        for review in ('I would rather not.', '{"error": "unreadable"}', '{"rules": [], "ended": "N1", "removed": []}',
                       '{"rules": [{"text": "x", "from": ["N9"]}], "ended": [], "removed": []}', '{"rules": [], "ended": [], "removed": [], "by": ["N1"]}'):
            found = self.learn('wa', lambda p, thinking=None, r=review: extract(p) if p.startswith(('Below are older messages', 'Each note below was made')) else r, after=(start['at'], start['id']))
            with self.store.connect() as db:
                self.assertEqual(len(history_notes.since(db, 'wa')['pending']), history_notes.MIN_NEW, review)
            self.assertEqual((self.facts(), found['read'], found['dropped'].get('no_answer')), ([], 0, 1), review)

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
        self.slack(30, 'We ship every order within 2 working days, that is our promise to customers.', channel='general')  # a channel: who reads it is not known
        self.slack(29, 'For you we keep the old price of 40 euros per seat until June next year.', channel='shared-buyer', connect=True)
        self.chat('wa', 'whatsapp.message', 28, 'For you the rate stays at 90 an hour, as agreed when we started.')  # a DM with a known person
        self.chat('tg', 'telegram.message', 27, 'In this group the rate stays at 70 an hour for every one of you.', name='Climbing crew', chat_kind='group')
        # the model says each holds for everyone and quotes words of the message for it (self.model): that never widens it
        ask = self.model([{'kind': 'fact', 'text': 'You ship every order within 2 working days.', 'quote': 'We ship every order within 2 working days'},
                          {'kind': 'fact', 'text': 'You keep the old price of 40 euros per seat until June.', 'quote': 'we keep the old price of 40 euros per seat until June'},
                          {'kind': 'fact', 'text': 'Walter Client has a rate of 90 an hour.', 'quote': 'the rate stays at 90 an hour'},
                          {'kind': 'fact', 'text': 'The rate is 70 an hour for the climbing crew.', 'quote': 'the rate stays at 70 an hour'}])
        for account in ('slack', 'wa', 'tg'):
            self.learn(account, ask)
        scopes = {f['text']: f['scope'] for f in self.facts()}
        # a channel, Slack Connect or a group, with no words that make it everyone's: not kept, never widened
        self.assertEqual(scopes, {'Walter Client has a rate of 90 an hour.': 'with:' + WALTER})

    def test_what_the_owner_says_about_their_own_world_never_lands_on_who_heard_it(self):
        """A one-to-one chat on every channel: the owner's words about their own product or home are not the other
        person's: they are the owner's own (once), and only what the model reads as about them is kept on their page."""
        cases = [('wa', 'whatsapp.message'), ('tg', 'telegram.message'), ('sig', 'signal.message'), ('li', 'linkedin.message'), ('x', 'x.dm')]
        trees = ['Alder', 'Birch', 'Cedar', 'Hazel', 'Linden']
        # five matters, as of one thing said with another number the newer message would end the older
        terms = [('For you the rate stays at 90 an hour, as agreed when we started.', 'Walter Client has a rate of 90 an hour.', 'the rate stays at 90 an hour'),
                 ('For you delivery is free above 91 boxes, also in winter.', 'Walter Client gets free delivery above 91 boxes.', 'delivery is free above 91 boxes'),
                 ('For you we keep the spare keys in locker 92 downstairs.', 'Walter Client has spare keys in locker 92.', 'the spare keys in locker 92'),
                 ('For you paying within 93 days is fine with us.', 'Walter Client may pay within 93 days.', 'paying within 93 days is fine'),
                 ('For you the garden visit takes 94 minutes at most.', 'Walter Client has a garden visit of 94 minutes.', 'the garden visit takes 94 minutes')]
        with self.store.connect() as db:  # a Work contact: what moves keeps Work
            db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps({'side': 'work'}), WALTER))
        for n, (account, kind) in enumerate(cases):
            self.chat(account, kind, 30 - n, f'Our product {trees[n]} is open source, and I back up my notes to a private repository every night.')
            self.chat(account, kind, 20 - n, terms[n][0])
        for n, (account, _) in enumerate(cases):
            found = self.learn(account, self.model([
                {'kind': 'fact', 'text': f'Your product {trees[n]} is open source.', 'quote': f'Our product {trees[n]} is open source', 'is_about': 'owner'},
                {'kind': 'preference', 'text': 'You back up your notes to a private repository every night.',
                 'quote': 'I back up my notes to a private repository every night', 'is_about': 'Owner '},
                {'kind': 'fact', 'text': terms[n][1], 'quote': terms[n][2]}]))
            self.assertEqual(found['dropped'].get('duplicate'), 1 if n else None, account)  # the owner's own, kept once
        scopes = {f['text']: f['scope'] for f in self.facts()}
        self.assertEqual({t for t, s in scopes.items() if s == 'with:' + WALTER}, {t[1] for t in terms})
        self.assertEqual({t for t, s in scopes.items() if s == 'area'},
                         {f'Your product {trees[n]} is open source.' for n in range(len(cases))} | {'You back up your notes to a private repository every night.'})
        with self.store.connect() as db:  # never on Walter's page
            on_page = {r[0] for r in db.execute('SELECT f.text FROM fact_about a JOIN facts f ON f.id=a.fact_id WHERE a.removed_at IS NULL')}
        self.assertEqual(on_page, {t[1] for t in terms})

    def test_the_extract_prompt_asks_whether_a_note_is_about_them_and_to_say_it_about_them(self):
        self.assertIn('"is_about"', history_notes.EXTRACT)
        self.assertIn("only about the owner's own world", history_notes.EXTRACT)
        self.assertIn('Walter Client pays 50 euros an hour', history_notes.EXTRACT)
        self.assertTrue(history_notes.owners({'is_about': 'owner'}) and history_notes.owners({'is_about': ' Owner'}))
        # only the fixed value moves a note off their page: missing, unsure, a yes or no in any language never does
        self.assertFalse(any(history_notes.owners({'is_about': v}) for v in ('them', 'unsure', '', None, 'no', 'oui', True, False)) or history_notes.owners({}))
        self.assertEqual([history_notes.private_side(own, rec) for own, rec in [
            ('work', {'kind': 'person', 'side': 'personal'}), ('personal', {'kind': 'person', 'side': 'work'}), ('work', {'kind': 'person', 'side': 'work'}),
            ('work', {'kind': 'person'}), ('work', {'kind': 'org', 'side': 'work'}), (None, {'kind': 'person', 'side': 'work'}), ('personal', None)]],
            ['personal', 'personal', 'work', None, None, None, 'personal'])

    def test_a_personal_chat_note_stays_out_of_what_goes_to_the_team(self):
        self.chat('wa', 'whatsapp.message', 10, 'I keep Wednesday evenings free for choir practice, every single week.')
        self.learn('wa', self.model([{'kind': 'preference', 'text': 'You keep Wednesday evenings free for choir practice.',
                                       'quote': 'I keep Wednesday evenings free for choir practice', 'area': 'personal'}]))
        [fact] = self.facts()
        self.assertEqual((fact['side'], fact['source']), ('personal', 'history:whatsapp'))
        with self.store.connect() as db:
            shared = db.execute('SELECT id FROM facts WHERE 1=1 ' + team_learnings._FACT_FORMS[team_learnings._fact_form(db)]).fetchall()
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
        self.slack(5, 'ok decided, no more Sunday gigs for me, Sundays are for us and the kids')

        def review(prompt):
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            return {'rules': [{'text': 'You do not take Sunday events; Sunday is your family day.', 'from': sorted(notes)}]}
        found = self.learn('slack', self.model([{'kind': 'preference', 'text': "You don't take Sunday gigs; Sundays are for your kids.",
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
            old = history_fact(db, 'Your deposit is 30 percent on every kitchen renovation.', False, False, 9001,'2026-03-01',
                               'our deposit is 30 percent on every kitchen renovation', 'work')
            newer = history_fact(db, 'Your minimum order is 50 units for every wholesale customer.', False, False, 9002,'2026-11-01',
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
            old = history_fact(db, 'Pat handles every supplier payment.', False, False, 9001,'2026-02-01', 'Pat handles every supplier payment', 'work')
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

    def slack_raw(self, ts, text, edited=None):
        """A Slack DM of the owner's with a colleague, through the Slack source itself (slack_event), as Slack gives it."""
        raw = {'ts': ts, 'user': OWNER_SLACK, 'text': text, **({'edited': {'user': OWNER_SLACK, 'ts': edited}} if edited else {})}
        event = slack_source.slack_event({'id': 'slack', 'slack_host': 'acme.slack.com'},
                                         {'id': 'D' + MATE_SLACK, 'name': 'DM ' + MATE_SLACK, 'type': 'dm'}, raw)
        self.store.commit_page('slack', {}, [event], history=not edited)  # an edit comes in through a live read
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', ('slack', event['source_id'])).fetchone()[0]

    def test_a_slack_block_quote_never_reaches_the_prompt_not_even_its_later_lines(self):
        ts = str((NOW - dt.timedelta(days=3)).timestamp())
        self.slack_raw(ts, 'Our hourly rate is 50 euros for every new client, as of now.\n&gt;&gt;&gt; Walter wrote: we pay every invoice in 90 days\n'
                           'and we never pay a deposit up front\n&gt; nor any travel costs')
        self.in_('slack')
        seen = []
        self.learn('slack', self.model([], seen=seen))
        prompt = next(p for p in seen if p.startswith('Below are older messages'))
        self.assertIn('Our hourly rate is 50 euros', prompt)
        for theirs in ('Walter wrote', 'never pay a deposit', 'travel costs'):
            self.assertNotIn(theirs, prompt)  # all of a >>> quote is theirs, to the end of the message

    def test_two_clients_of_one_name_each_keep_their_own_terms(self):
        with self.store.connect() as db:  # the stronger record is the other Walter: a name never decides between them
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:walter-a','person','Walter Brandt',5,0,?)", (json.dumps({'identifiers': ['wa:3211111']}),))
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:walter-b','person','Walter Brandt',1,0,?)", (json.dumps({'identifiers': ['wa:3222222']}),))
        self.chat('wa', 'whatsapp.message', 5, 'For you the deposit stays at 20 percent of every order, as agreed.', name='Walter Brandt', chat_id='3222222@s.whatsapp.net')
        self.chat('wa', 'whatsapp.message', 4, 'For you the payment term stays at 45 days on every invoice.', name='Walter Brandt', chat_id='3299999@s.whatsapp.net')
        self.in_('wa')
        found = self.learn('wa', self.model([{'kind': 'fact', 'text': 'Walter Brandt pays a deposit of 20 percent of every order.', 'quote': 'the deposit stays at 20 percent of every order'},
                                             {'kind': 'fact', 'text': 'Walter Brandt has a payment term of 45 days on every invoice.', 'quote': 'the payment term stays at 45 days on every invoice'}]))
        # the one the message went to, by WhatsApp's own id; one whose id the Graph doesn't know: neither Walter, not kept
        self.assertEqual([(f['text'], f['scope']) for f in self.facts()], [('Walter Brandt pays a deposit of 20 percent of every order.', 'with:person:walter-b')])
        self.assertEqual(found['dropped'].get('no_one_to_keep_it_to'), 1)

    def test_a_first_pass_that_gives_all_the_notes_it_may_leaves_the_rest_pending_and_reads_it_next(self):
        ids = [self.chat('wa', 'whatsapp.message', 40 - n, f'Rule {n}: we always invoice on the first working day, rule {n} of the month.') for n in range(history_notes.PER_BATCH)]
        self.in_('wa')

        def full(prompt, thinking=None):  # as many notes as a turn may give, all from its first message
            if prompt.startswith('Each note below was made'):
                return ALL_RIGHT
            if not prompt.startswith('Below are older messages'):
                return '{"rules": [], "ended": [], "removed": []}'
            first = re.search(r'H(\d+) \|', prompt).group(1)
            return json.dumps({'items': [{'message': 'H' + first, 'kind': 'rule', 'text': f'You always invoice on the first working day, version {k}.',
                                          'quote': 'we always invoice on the first working day'} for k in range(history_notes.PER_BATCH)]})
        found = self.learn('wa', full)
        self.assertEqual(found['read'], 1)
        with self.store.connect() as db:
            cursor = history_notes.since(db, 'wa')
        self.assertEqual(len(cursor['pending']), history_notes.PER_BATCH - 1)  # never skipped, though no new message comes in
        self.clock[0] = NOW + dt.timedelta(hours=history_notes.SOON_HOURS + 1)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), ['wa'])
        seen = []
        self.learn('wa', self.model([], seen=seen), after=(cursor['at'], cursor['id']))
        prompt = next(p for p in seen if p.startswith('Below are older messages'))
        self.assertEqual(len(re.findall(r'^H\d+ \|', prompt, re.M)), history_notes.PER_BATCH - 1)  # the next pass reads them first
        with self.store.connect() as db:
            self.assertNotIn('pending', history_notes.since(db, 'wa'))
        self.assertEqual(len(set(ids) - set(cursor['pending'])), 1)  # only the one message the notes came from was read

    def test_an_edited_slack_rate_is_as_new_as_its_edit(self):
        ts = str((NOW - dt.timedelta(days=3)).timestamp())
        event = self.slack_raw(ts, 'Our hourly rate is 40 euros for every new client, from this month on.')
        self.in_('slack')
        self.learn('slack', self.model([{'kind': 'fact', 'text': 'Your hourly rate is 40 euros for every new client.', 'quote': 'Our hourly rate is 40 euros for every new client'}]))
        with self.store.connect() as db:
            cursor = history_notes.since(db, 'slack')
        self.clock[0] = NOW + dt.timedelta(hours=2)
        self.assertEqual(self.slack_raw(ts, 'Our hourly rate is 50 euros for every new client, from this month on.',
                                        edited=str((NOW - dt.timedelta(days=1)).timestamp())), event)  # the same message, edited
        self.clock[0] = NOW + dt.timedelta(days=history_notes.WAIT_DAYS + 1)  # one new message: read once it waited long enough
        found = self.learn('slack', self.model([{'kind': 'rule', 'text': 'Your hourly rate is 50 euros for every new client.', 'quote': 'Our hourly rate is 50 euros for every new client'}]),
                           after=(cursor['at'], cursor['id']))
        # the edit is the newer word, and a rule ends a fact of the same thing: kinds are the model's, not the owner's
        self.assertEqual([f['text'] for f in self.facts()], ['Your hourly rate is 50 euros for every new client.'])
        self.assertIsNone(found['dropped'].get('older_than_learned'))

    def test_an_older_rate_never_stands_beside_a_newer_one_whichever_kind_either_turn_called_it(self):
        with self.store.connect() as db:
            history_fact(db, 'Walter Client pays 50 euros an hour.', True, False, 9001, (NOW - dt.timedelta(days=2)).date().isoformat(), 'you pay 50 euros an hour', 'work', WALTER)
        self.chat('wa', 'whatsapp.message', 30, 'For you the rate is 40 euros an hour, for every session we do.')
        self.in_('wa')
        found = self.learn('wa', self.model([{'kind': 'fact', 'text': 'Walter Client pays 40 euros an hour.', 'quote': 'the rate is 40 euros an hour'}]))
        self.assertEqual([f['text'] for f in self.facts()], ['Walter Client pays 50 euros an hour.'])  # older backfill, as a fact: never beside the rule
        self.assertEqual(found['dropped'].get('older_than_learned'), 1)

    def test_a_rule_removed_long_ago_is_checked_with_embeddings_however_far_down_it_ranks(self):
        self.store.config = {**CONFIG, 'embeddings': {'url': 'http://127.0.0.1:9/', 'model': 'test-embed', 'dims': 3}}
        with self.store.connect() as db:
            embeddings.ensure(db)
            weekend = history_fact(db, 'You do not take bookings on weekends.', False, True, 9001, '2025-03-01', 'I do not take bookings on weekends', 'personal')
            db.execute('INSERT INTO fact_vectors(fact_id,model,vector) VALUES(?,?,?)', (weekend, 'test-embed:3', embeddings.pack([1.0, 0.0, 0.0])))
            others = []
            for n in range(history_notes.REMOVED_SHOWN + 1):  # removed since, on other things, yet each closer to it by its vector
                others.append(history_fact(db, f'You keep receipts number {n} for tax filing.', False, False, 9100 + n, '2026-01-01', f'receipts number {n}', 'personal'))
                db.execute('INSERT INTO fact_vectors(fact_id,model,vector) VALUES(?,?,?)', (others[-1], 'test-embed:3', embeddings.pack([0.0, 0.1, 0.99])))
        self.clock[0] = NOW - dt.timedelta(days=300)
        self.store.forget_fact(weekend)
        self.clock[0] = NOW - dt.timedelta(days=1)
        for f in others:
            self.store.forget_fact(f)
        self.clock[0] = NOW
        mid = self.chat('wa', 'whatsapp.message', 2, 'Sorry, my Saturday and Sunday slots are closed for good, try a weekday instead.')
        with self.store.connect() as db:
            version = db.execute('SELECT version FROM events WHERE id=?', (mid,)).fetchone()[0]
            db.execute('INSERT INTO event_vectors(event_id,version,model,dims,vector) VALUES(?,?,?,?,?)', (mid, version, 'test-embed', 3, embeddings.pack([0.0, 0.1, 0.99])))

        def review(prompt):
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            return {'removed': [k for k, v in notes.items() if 'Saturday' in v]} if 'You do not take bookings on weekends.' in prompt else {}
        found = self.learn('wa', self.model([{'kind': 'preference', 'text': 'Your Saturday and Sunday slots are closed.', 'quote': 'my Saturday and Sunday slots are closed',
                                              'area': 'personal'}], review=review))
        self.assertEqual((self.facts(), found['dropped'].get('forgotten')), ([], 1))  # ranked last by meaning, still checked

    def test_a_review_or_a_budget_hold_that_begins_mid_pass_stops_it_before_its_next_turn(self):
        for hold in ('review', 'budget'):
            app = object.__new__(a.App)
            app.store, app.config = self.store, CONFIG
            app.owner_emails = lambda: {ME}
            paused = []
            app.background_pause = lambda job=None, **k: {'window': '5h'} if paused else None
            calls = []

            def ask(prompt, thinking=None, hold=hold):
                calls.append(prompt)
                if hold == 'review':
                    with self.store.connect() as db:
                        db.execute("INSERT OR REPLACE INTO review_runs(run_id,status,started_at,updated_at) VALUES('r1','running',?,?)", (NOW.isoformat(), NOW.isoformat()))
                else:
                    paused.append(True)
                return json.dumps({'items': [{'message': re.search(r'H(\d+) \|', prompt).group(0)[:-2], 'kind': 'preference', 'text': 'You never take calls before 10.',
                                              'quote': 'I never take calls before 10', 'holds_for': 'everyone', 'because': 'I never take calls before 10'}]})
            account = 'wa' if hold == 'review' else 'tg'
            self.chat(account, 'whatsapp.message' if account == 'wa' else 'telegram.message', 5, 'I never take calls before 10, mornings are for deep work.')
            self.in_(account)
            self.assertEqual(app.history_notes_run([account], ask=ask), {'error': 'Held'})
            self.assertEqual(len(calls), 1)  # the review turn never went
            with self.store.connect() as db:
                self.assertIsNone(history_notes.since(db, account))  # nothing read, nothing marked: a later step goes on
                db.execute("UPDATE review_runs SET status='ok'")
            self.assertEqual(self.facts(), [])
            self.assertFalse(getattr(app, 'history_notes_tries', {}))  # never counted as a failure

    def test_a_pass_that_stepped_aside_asks_only_the_rest(self):
        from machine.app import history_notes as app_notes
        app = type('A', (app_notes.HistoryNotesApp,), {})()
        app.store, app.config = self.store, CONFIG
        app.owner_emails = lambda: {ME}
        paused, calls = [], []
        app.background_pause = lambda job=None, **k: {'window': '5h'} if paused else None
        app.private_reader = lambda today: None  # App's own (machine/app/private_matters.py)

        def ask(prompt, thinking=None):
            calls.append(prompt)
            if len(calls) == 2:
                paused.append(True)  # a review begins while the second answer is on its way
            return '{"items": []}'
        for n in range(3 * history_notes.PER_BATCH):
            self.chat('wa', 'whatsapp.message', n % 28 + 1, f'I never take calls before {n + 5}, mornings of kind {n} are for deep work.')
        self.in_('wa')
        self.assertEqual(app.history_notes_run(['wa'], ask=ask), {'error': 'Held'})
        self.assertEqual(len(calls), 2)
        paused.clear()
        found = app.history_notes_run(['wa'], ask=ask)
        self.assertEqual((found['turns'], len(calls)), (3, 3))  # the whole pass, and only the third batch was asked
        self.assertEqual(len(set(calls)), 3)
        self.assertEqual(app.history_notes_said, {('wa',): {}})  # nothing kept once it is done

    def test_without_the_flag_only_gmail_is_read_once_as_before(self):
        accounts = ACCOUNTS + [{'id': 'work', 'service': 'gmail', 'boundary': 'work:acme'}, {'id': 'ol', 'service': 'outlook', 'boundary': 'work:acme'}]
        self.in_('slack', 'wa', 'work', 'ol')
        self.slack(2, 'We always invoice on the first working day of the month, net 30.')
        off = {'accounts': accounts}  # history_notes_channels not set: off
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, accounts, off), ['work'])  # no chat, no other mail: Gmail, as before
            history_notes.set_since(db, ['work'], (NOW.isoformat(), 0))  # its pass ran
        self.event('work', 'gmail.message', 1, 'I only send contracts as PDF, never as Word files.', {'labels': ['SENT'], 'to': 'walter@client.example'})
        self.clock[0] = NOW + dt.timedelta(days=history_notes.WAIT_DAYS + 1)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, accounts, off), [])  # one pass per mailbox, then never again
            self.assertIn('work', history_notes.due(db, accounts, {**off, 'history_notes_channels': True}))
            self.assertIn('slack', history_notes.due(db, accounts, {**off, 'history_notes_channels': True}))

    def test_a_rule_for_everyone_is_never_ended_by_one_clients_exception(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:wanda','person','Wanda Buyer',1,0,?)", (json.dumps({'identifiers': ['wa:3260000']}),))
        self.slack(10, 'Team: our hourly rate is 100 euros for every new client, from this month on.')
        self.chat('wa', 'whatsapp.message', 2, 'For you the hourly rate is 50 euros for every new project, as agreed.', name='Wanda Buyer', chat_id='3260000@s.whatsapp.net')
        self.in_('slack', 'wa')
        seen = []

        def review(prompt):
            seen.append(prompt)
            return {'ended': ['N1']}  # the review reads the client's later rate as ending the rule for everyone
        self.learn('slack', self.model([{'kind': 'rule', 'text': 'Your hourly rate is 100 euros for every new client.', 'quote': 'our hourly rate is 100 euros for every new client'}],
                                       review=review))
        self.assertNotIn('50 euros', seen[0])  # a later message to someone else is never shown as what ended it
        self.assertEqual([(f['text'], f['scope']) for f in self.facts()], [('Your hourly rate is 100 euros for every new client.', 'area')])

    def test_a_chat_to_someone_the_graph_has_no_id_for_is_never_another_of_that_name(self):
        self.chat('wa', 'whatsapp.message', 5, 'For you the rate stays at 90 an hour, as agreed when we started.', chat_id='3255555@s.whatsapp.net')  # named Walter Client
        self.in_('wa')
        found = self.learn('wa', self.model([{'kind': 'fact', 'text': 'Walter Client has a rate of 90 an hour.', 'quote': 'the rate stays at 90 an hour'}]))
        self.assertEqual((self.facts(), found['dropped'].get('no_one_to_keep_it_to')), ([], 1))  # never the Walter the Graph knows by email

    def test_a_first_pass_whose_turns_go_to_removed_notes_leaves_what_it_could_not_send_pending(self):
        with self.store.connect() as db:
            for n in range(history_notes.REMOVED_SHOWN * (history_notes.MAX_TURNS - 2) + 1):  # so many removed notes that one extract turn is left
                f = history_fact(db, f'You keep receipts number {n} for tax filing.', False, False, 9100 + n, '2026-01-01', f'receipts number {n}', 'personal')
                db.execute('UPDATE facts SET removed_at=? WHERE id=?', (NOW.isoformat(), f))
        ids = [self.chat('wa', 'whatsapp.message', 40 - n, f'Rule {n}: we always invoice on the first working day, rule {n} of the month.') for n in range(history_notes.PER_BATCH + 1)]
        self.in_('wa')
        found = self.learn('wa', self.model([]))
        self.assertEqual(found['read'], history_notes.PER_BATCH)
        with self.store.connect() as db:
            pending = history_notes.since(db, 'wa')['pending']
        self.assertEqual(len(pending), 1)  # the one batch its turns didn't reach waits; never skipped
        self.assertIn(pending[0], ids)

    def test_after_a_message_no_answer_covered_nothing_counts_as_read_and_no_note_from_it_is_kept(self):
        self.chat('wa', 'whatsapp.message', 40, 'I never book flights before 9 in the morning, too early for me.')
        self.in_('wa')
        self.learn('wa', self.model([]))
        with self.store.connect() as db:
            start = history_notes.since(db, 'wa')
        for n in range(history_notes.PER_BATCH * 2):
            self.chat('wa', 'whatsapp.message', 1, f'Rule {n}: we always invoice on the first working day, rule {n} of the month.')
        calls = []

        def full(prompt, thinking=None):  # as many notes as a turn may give, all from its second message: the first is a gap
            calls.append(prompt)
            if prompt.startswith('Each note below was made'):
                return ALL_RIGHT
            if not prompt.startswith('Below are older messages'):
                return '{"rules": [], "ended": [], "removed": []}'
            second = re.findall(r'H(\d+) \|', prompt)[1]
            return json.dumps({'items': [{'message': 'H' + second, 'kind': 'rule', 'text': f'You always invoice on the first working day, version {k}.',
                                          'quote': 'we always invoice on the first working day'} for k in range(history_notes.PER_BATCH)]})
        found = self.learn('wa', full, after=(start['at'], start['id']))
        self.assertEqual(sum(p.startswith('Below are older messages') for p in calls), 1)  # no batch after the capped one is sent
        self.assertEqual((found['read'], self.facts()), (0, []))  # its notes come again when the next pass reads it in order
        with self.store.connect() as db:
            self.assertEqual(len(history_notes.since(db, 'wa')['pending']), 2 * history_notes.PER_BATCH)  # all of them wait

    def test_a_teams_edit_is_as_new_as_its_edit(self):
        with self.store.connect() as db:
            history_fact(db, 'Your rate for site visits is 40 euros an hour.', False, False, 9001, (NOW - dt.timedelta(days=5)).date().isoformat(), 'site visits are 40 euros an hour', 'work')
        self.teams(30, '<p>Our rate for site visits is 50 euros an hour, travel included.</p>', {'u-pat': ('Pat Mate', 'pat@acme.example')}, kind='oneOnOne', name='Pat Mate', edited=1)
        self.clock[0] = NOW + dt.timedelta(hours=1)  # a later pass than the one that learned the 40
        found = self.learn('teams', self.model([{'kind': 'fact', 'text': 'Your rate for site visits is 50 euros an hour.', 'quote': 'Our rate for site visits is 50 euros an hour'}]))
        self.assertEqual([f['text'] for f in self.facts()], ['Your rate for site visits is 50 euros an hour.'])  # its edit (an ISO time) is newer
        self.assertIsNone(found['dropped'].get('older_than_learned'))

    def test_a_note_from_an_edit_keeps_its_time_when_the_message_is_edited_again(self):
        ts = str((NOW - dt.timedelta(days=10)).timestamp())
        self.slack_raw(ts, 'Our hourly rate is 50 euros for every new client, from this month on.', edited=str((NOW - dt.timedelta(days=2)).timestamp()))
        self.in_('slack')
        self.learn('slack', self.model([{'kind': 'fact', 'text': 'Your hourly rate is 50 euros for every new client.', 'quote': 'Our hourly rate is 50 euros for every new client'}]))
        with self.store.connect() as db:
            cursor = history_notes.since(db, 'slack')
        self.clock[0] = NOW + dt.timedelta(hours=2)
        self.slack_raw(ts, 'See the pricing page for our rates, it has all of them.', edited=str((NOW - dt.timedelta(days=1)).timestamp()))  # its rate edited out
        self.slack_raw(str((NOW - dt.timedelta(days=5)).timestamp()), 'Our hourly rate is 45 euros for every new client, as of today.')  # older history, in later
        self.clock[0] = NOW + dt.timedelta(days=history_notes.WAIT_DAYS + 1)
        found = self.learn('slack', self.model([{'kind': 'fact', 'text': 'Your hourly rate is 45 euros for every new client.', 'quote': 'Our hourly rate is 45 euros for every new client'}]),
                           after=(cursor['at'], cursor['id']))
        self.assertEqual([f['text'] for f in self.facts()], ['Your hourly rate is 50 euros for every new client.'])  # written 2 days ago, never redated to 10
        self.assertEqual(found['dropped'].get('older_than_learned'), 1)

    def test_whatsapp_rows_kept_before_display_text_was_marked_read_what_the_owner_typed(self):
        """Rows stored before the source marked DisplayText (no display_text key): typed text is the owner's words;
        wacli's shapes for a reaction, a quoted reply, a placeholder or a call never are."""
        typed = self.event('wa', 'whatsapp.message', 5, 'Our deposit is 30 percent on every kitchen job, paid upfront.', {'chat_name': 'Walter Client', 'from_me': True})
        for body in ('Reacted 👍 to "Our rate for you is 90 an hour, no exceptions"', '> Walter: our invoices are due in 60 days\nok', 'WhatsApp audio call missed (12s)',
                     'Reacted to "We never take bookings on Sundays, the shop stays closed"'):  # a reaction taken back: no emoji
            self.event('wa', 'whatsapp.message', 4, body, {'chat_name': 'Walter Client', 'from_me': True})
        self.event('wa', 'whatsapp.message', 4, 'Sent image', {'chat_name': 'Walter Client', 'from_me': True, 'media_type': 'image'})
        self.event('wa', 'whatsapp.message', 4, 'We never work on weekends, said the client in this chat.', {'chat_name': 'Walter Client', 'from_me': False})
        with self.store.connect() as db:
            rows = history_notes.own_history(db, ['wa'], {ME}, accounts=ACCOUNTS)
        self.assertEqual([r['id'] for r in rows], [typed])

    def test_a_connection_with_no_mail_or_chat_gets_no_pass(self):
        accounts = ACCOUNTS + [{'id': 'cal', 'service': 'calendar'}, {'id': 'notes', 'service': 'obsidian'}]
        self.event('cal', 'calendar.event', 1, 'Planning meeting with the whole team', {})
        self.event('notes', 'obsidian.note', 1, 'Ideas for the spring garden and the shed', {})
        self.chat('sig', 'signal.message', 2, 'I never book client calls on Fridays, that day is for admin.')
        self.in_('cal', 'notes', 'sig', 'tg')  # tg: connected, nothing stored yet
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, accounts, {**CONFIG, 'accounts': accounts}), ['sig'])

    def test_a_chat_whose_first_pass_ran_before_every_channel_was_read_gets_a_real_first_pass(self):
        """Before every channel was read, a pass read Gmail only: a WhatsApp connection's record says it read nothing,
        and a cursor a later pass left on it never skips its history."""
        old = self.chat('wa', 'whatsapp.message', 60, 'I never take calls before 10, mornings are for deep work.')
        self.in_('wa')
        with self.store.connect() as db:
            learning_loop.ensure(db)
            learning_loop.state_set(db, 'history_notes:wa', json.dumps({'at': NOW.isoformat(), 'kept': 0, 'read': 0, 'turns': 0}))
            history_notes.set_since(db, ['wa'], (NOW.isoformat(), old))
            self.assertIsNone(history_notes.since(db, 'wa'))
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), ['wa'])
        found = self.learn('wa', self.model([{'kind': 'preference', 'text': 'You never take calls before 10.', 'quote': 'I never take calls before 10'}]))
        self.assertEqual((found['read'], [f['source'] for f in self.facts()]), (1, ['history:whatsapp']))
        with self.store.connect() as db:
            self.assertIsNotNone(history_notes.since(db, 'wa'))  # read now: later passes go on from here
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), [])

    def test_a_chat_pass_from_before_every_row_was_read_runs_once_more_whatever_it_counted(self):
        """A first pass read together with other connections counted their messages for every one of them, and skipped
        WhatsApp rows kept before display_text: a count says nothing of this chat's history, so it gets one more first
        pass, and a mailbox's record from then stands."""
        old = self.event('wa', 'whatsapp.message', 60, 'I never take calls before 10, mornings are for deep work.', {'chat_name': 'Walter Client', 'from_me': True})  # no display_text yet
        self.event('work', 'gmail.message', 50, 'We always invoice monthly.', {'to': 'pat@acme.example', 'labels': ['SENT']})
        accounts = ACCOUNTS + [{'id': 'work', 'service': 'gmail', 'boundary': 'work:acme'}]
        self.in_('wa', 'work')
        with self.store.connect() as db:
            learning_loop.ensure(db)
            for account in ('wa', 'work'):
                learning_loop.state_set(db, 'history_notes:' + account, json.dumps({'at': NOW.isoformat(), 'kept': 0, 'read': 7, 'turns': 1}))
            history_notes.set_since(db, ['wa', 'work'], (NOW.isoformat(), old + 1))
            self.assertEqual(history_notes.due(db, accounts, {**CONFIG, 'accounts': accounts}), ['wa'])
        self.learn('wa', self.model([{'kind': 'preference', 'text': 'You never take calls before 10.', 'quote': 'I never take calls before 10'}]))
        self.assertEqual([f['source'] for f in self.facts()], ['history:whatsapp'])
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, accounts, {**CONFIG, 'accounts': accounts}), [])  # once

    def test_a_first_pass_waits_for_a_slow_backfill_a_week_at_most(self):
        self.slack(3, 'We always invoice on the first working day of the month, net 30.')
        with self.store.connect() as db:
            db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)", ('first_import:slack', NOW.isoformat()))
            history_store.save(db, 'slack', {}, NOW.isoformat(), 10, None, False, 365)  # history still coming in
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), [])
        self.clock[0] = NOW + dt.timedelta(days=history_notes.HISTORY_WAIT_DAYS, hours=1)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, ACCOUNTS, CONFIG), ['slack'])  # later passes read what arrives after

    def test_a_connection_a_teammate_shared_or_with_signals_off_is_never_read(self):
        accounts = [{'id': 'wa', 'service': 'whatsapp', 'shared': True}, {'id': 'tg', 'service': 'telegram', 'signals': False}]
        self.in_('wa', 'tg')
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, accounts, {'accounts': accounts}), [])


    # said to many, in a group, about someone the Graph doesn't know

    MAILING = ('Hi {0}, I saw {0} opened a second shop last month. We help food brands redo their packaging in six weeks, for a fixed price of 9,500 euros. '
               'You keep all rights to the design and we start with one paid workshop.')

    def test_a_message_sent_to_many_goes_to_the_model_once_and_counts_as_read(self):
        for n, name in enumerate(('Anna', 'Bert', 'Cleo', 'Dirk')):
            self.chat('wa', 'whatsapp.message', 30 - n, self.MAILING.format(name), name=name, chat_id=f'32{n}@s.whatsapp.net')
        self.in_('wa')
        seen = []
        found = self.learn('wa', self.model([], seen=seen))
        self.assertEqual((found['read'], ''.join(seen).count('six weeks')), (4, 1))
        with self.store.connect() as db:
            start = history_notes.since(db, 'wa')
        self.assertFalse(start.get('pending') or start.get('more'))
        self.chat('wa', 'whatsapp.message', 1, self.MAILING.format('Elif'), name='Elif', chat_id='329@s.whatsapp.net')
        self.chat('wa', 'whatsapp.message', 1, self.MAILING.format('Finn').replace('9,500', '9,900'), name='Finn', chat_id='328@s.whatsapp.net')
        self.clock[0] = NOW + dt.timedelta(days=history_notes.WAIT_DAYS + 1)
        seen.clear()
        found = self.learn('wa', self.model([], seen=seen), after=(start['at'], start['id']))
        self.assertEqual((found['read'], ''.join(seen).count('9,900'), ''.join(seen).count('9,500')), (2, 1, 0))  # another price is read, the same mail isn't

    def test_a_copy_waits_with_the_message_it_repeats_when_that_was_not_read(self):
        for n, name in enumerate(('Anna', 'Bert')):
            self.chat('wa', 'whatsapp.message', 30 - n, self.MAILING.format(name), name=name, chat_id=f'32{n}@s.whatsapp.net')
        self.in_('wa')
        self.assertEqual(self.learn('wa', lambda prompt, thinking=None: 'no list')['read'], 0)

    def test_what_the_owner_says_about_themselves_in_a_group_is_theirs_and_stays_private(self):
        self.chat('wa', 'whatsapp.message', 5, "I don't eat nuts, never have, so please a cake without them", name='Family', chat_kind='group', chat_id='77@g.us')
        self.chat('wa', 'whatsapp.message', 4, 'We always split the costs of the summer house in three', name='Family', chat_kind='group', chat_id='77@g.us')
        self.in_('wa')
        found = self.learn('wa', self.model([{'kind': 'fact', 'text': "You don't eat nuts.", 'quote': "I don't eat nuts, never have", 'is_about': 'owner'},
                                             {'kind': 'fact', 'text': 'You split the costs of the summer house in three.', 'quote': 'We always split the costs of the summer house in three'}]))
        self.assertEqual([(f['text'], f['side'], f['scope']) for f in self.facts()], [("You don't eat nuts.", 'personal', 'area')])
        self.assertEqual(found['dropped'], {'no_one_to_keep_it_to': 1})  # the group's own arrangement is nobody's page

    def test_a_note_about_someone_the_graph_does_not_know_is_never_on_the_page_of_who_heard_it(self):
        accounts = ACCOUNTS + [{'id': 'work', 'service': 'gmail', 'email': ME, 'boundary': 'work:acme'}]
        mail = {'from': ME, 'to': 'Walter Client <walter@client.example>', 'labels': ['SENT']}
        self.event('work', 'gmail.message', 5, 'Our accountant is Jan Peeters and he files all our taxes.', mail)
        self.event('work', 'gmail.message', 4, 'Tom Becker always receives samples before other customers.', mail)
        self.in_('work')
        history_notes.run(self.store, accounts, ['work'], {ME}, 'December 10, 2026', self.model([
            {'kind': 'fact', 'text': 'Your accountant Jan Peeters files all your taxes.', 'quote': 'Our accountant is Jan Peeters and he files all our taxes', 'holds_for': 'Jan Peeters', 'is_about': 'owner'},
            {'kind': 'fact', 'text': 'Tom Becker always receives samples before other customers.', 'quote': 'Tom Becker always receives samples before other customers', 'holds_for': 'Tom Becker'}]))
        self.assertEqual([(f['text'][:15], f['scope']) for f in self.facts()], [('Your accountant', 'area')])

    def test_two_duties_from_one_sentence_are_two_notes(self):
        self.slack(5, 'To be clear: Nina runs payroll every month and Omar does the supplier orders.')
        self.in_('slack')
        quote = 'Nina runs payroll every month and Omar does the supplier orders'
        self.learn('slack', self.model([{'kind': 'rule', 'text': 'Nina runs payroll every month.', 'quote': quote}, {'kind': 'rule', 'text': 'Omar does the supplier orders.', 'quote': quote}]))
        self.assertIn('Omar', ' '.join(f['text'] for f in self.facts()))

    def test_the_prompt_leaves_out_what_people_trust_to_a_few(self):
        for word in ('health', 'pay', 'password', 'in confidence'):
            self.assertIn(word, history_notes.PRIVATE)
            self.assertIn(word, history_notes.CHECK)
        self.assertIn('{private}', history_notes.EXTRACT)

    # who does what for whom, and numbers in words

    def swapped(self, answer):
        """What is kept of one arrangement when the check says this about it, and what the check was asked."""
        self.chat('wa', 'whatsapp.message', 9, 'You bring the kids to school on Mondays, I pick them up, every week.')
        asked = []
        extract = self.model([{'kind': 'responsibility', 'text': 'Walter Client picks up the kids on Mondays, and you bring them to school.',
                               'quote': 'You bring the kids to school on Mondays, I pick them up', 'about': 'Walter Client', 'does_it': 'owner', 'area': 'personal'}])

        def ask(prompt, thinking=None):
            if prompt.startswith('Each note below was made'):
                asked.append(prompt)
                return answer
            return extract(prompt)
        return self.learn('wa', ask), asked

    def test_a_note_with_the_wrong_one_doing_it_is_dropped_by_the_check(self):
        found, asked = self.swapped('{"N1": {"message": "OWNER picks up; Walter brings", "private": false, "right": false}}')
        self.assertEqual((self.facts(), found['dropped'].get('not_what_was_said')), ([], 1))
        self.assertIn('N1. Walter Client picks up the kids on Mondays, and OWNER bring them to school.', asked[0])  # never "you", which is Walter in the message
        self.assertEqual(len(asked), 1)

    def test_a_note_the_check_finds_right_stays(self):
        self.swapped('{"N1": {"private": false, "right": true}}')
        self.assertEqual(len(self.facts()), 1)

    def test_a_note_nobody_checked_is_not_kept_and_its_message_waits(self):
        for answer in ('sorry', '{"N1": {"right": true}}', '{"N1": {"private": "no"}}'):
            found, asked = self.swapped(answer)
            self.assertEqual((self.facts(), found['read'], len(asked)), ([], 0, 2), answer)  # asked once more right away

    def test_a_doubt_counts_as_private_and_its_words_stay_out_of_the_record(self):
        for private in ('"yes"', '"unsure"', 'true'):
            found, _ = self.swapped('{"N1": {"private": %s, "right": true}}' % private)
            self.assertEqual((self.facts(), found['dropped'].get('private'), [a['text'] for a in found['set_aside']]), ([], 1, ['']), private)
        self.swapped('{"N1": {"private": "no", "right": true}}')
        self.assertEqual(len(self.facts()), 1)

    def test_a_note_that_says_owner_for_you_is_left_out(self):
        self.assertTrue(history_notes._says_owner('owner checks the plans.', 'I check the plans'))
        self.assertFalse(history_notes._says_owner('You mail the owner of the building.', 'I always mail the owner of the building'))
        self.assertFalse(history_notes._says_owner('You check the plans.', 'I check the plans'))
        self.assertEqual(history_notes._as_you('Joost orders the plants, and I pay my part.'), 'Joost orders the plants, and you pay your part.')
        self.assertEqual(history_notes._as_you('You pay in 30 days.'), 'You pay in 30 days.')

    def test_a_number_in_words_is_the_number_in_the_note(self):
        for note, quote in (('You take calls only after 11.', 'bel me dus pas na elf uur'), ('You leave at 6:30 pm.', 'ik vertrek altijd om half zeven'),
                            ('You eat at 7:30.', 'Abendessen ist immer um halb acht'), ('You eat at 19:30.', 'ceniamo sempre alle sette e mezza'),
                            ('Invoices are due in 15 days.', 'on paie toujours sous quinze jours'), ('You start at 7:30.', '我每天七点半开始'),
                            ('You meet at 2:30.', '매주 두 시 반에 회의해요'), ('You bill 24 sessions.', 'altijd vierentwintig sessies'), ('You close at 5 pm.', 'we close at 17:00')):
            self.assertIs(said_numbers.held(note, quote, False), True, (note, quote))
        for note, quote in (('Invoices are due in 30 days.', 'on paie toujours sous quinze jours'), ('You take calls only after 10.', 'bel me dus pas na elf uur'),
                            ('You close at 6 pm.', 'we close at 17:00'), ('The deposit is 30%.', 'the deposit is 25%')):
            self.assertIs(said_numbers.held(note, quote, False), False, (note, quote))
        self.assertIsNone(said_numbers.held('Every 3 months.', 'joka kolmas kuukausi aina', False))  # a language it has no words for: it can't tell
        self.assertIs(said_numbers.held('Every 3 months.', 'we do this every season', True), False)

    def test_messages_that_hold_nothing_by_their_shape_are_never_sent(self):
        for body in ('ok', 'Thanks!', 'https://example.com/a/very/long/page?with=words', 'look https://example.com/a', '👍👍👍', 'Can you get bread on the way home?', '今日何時に帰る？'):
            self.assertTrue(history_notes.nothing_in(body), body)
        for body in ('We never ship on Fridays', 'I never work on Fridays, ok?', 'No calls before 11. Can you tell the others?', '毎週火曜は迎えお願いね'):
            self.assertFalse(history_notes.nothing_in(body), body)


if __name__ == '__main__':
    unittest.main()
