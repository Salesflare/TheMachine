"""Notes from the owner's older email (machine/learning/history_notes.py): once a mailbox's history and live sync are in, one bounded pass
reads only what the owner wrote themselves in history and keeps how they work as facts and rules, in their words, with
the day they wrote it. Code decides over the model: the quote must be the owner's, a note says no more than it, a
removed note never comes back, one client's deal stays theirs only when the owner's words say so, the newer wins, and
nothing is ever a to-do. A Personal note stays out of what goes to the team."""
import datetime as dt
import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from seams import patch_everywhere

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location('history_notes_assistant', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from machine.help import chat as help_chat  # noqa: E402
from machine.learning import history_notes  # noqa: E402
from machine.app import history_notes as history_notes_app  # noqa: E402
from machine.learning import team_learnings  # noqa: E402
from machine.store import history as history_store  # noqa: E402
from machine.store.facts import history_fact  # noqa: E402

NOW = dt.datetime(2026, 10, 16, 12, tzinfo=dt.timezone.utc)
ME = 'sam@acme.example'
CONFIG = {'accounts': [{'id': 'work', 'service': 'gmail', 'email': ME, 'boundary': 'work:acme'}], 'owner_name': 'Sam Owner',
          'history_notes_channels': True}  # later passes; without it, one pass per mailbox (test_without_the_flag_...)
WALTER = 'email:walter@client.example'


class HistoryNotes(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.store.config = CONFIG
        self.store.accounts = CONFIG['accounts']
        started = patch_everywhere(a, 'now', lambda: NOW.isoformat())
        started.start()
        self.addCleanup(started.stop)
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','Walter Client',1,0,'{}')", (WALTER,))
        self.n = 0
        self.checks = []
        self.thinking = []

    def mail(self, days, body, to='Pat Colleague <pat@acme.example>', mine=True, history=True, title='Re: work'):
        self.n += 1
        meta = {'from': f'Sam Owner <{ME}>' if mine else 'Other <other@else.example>', 'to': to, 'thread_id': f't{self.n}',
                'labels': ['SENT'] if mine else ['INBOX']}
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{self.n}', 'kind': 'gmail.message',
                                             'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(), 'title': title, 'body': body,
                                             'metadata': meta, 'deleted': False}], history=history)
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f'm{self.n}',)).fetchone()[0]

    def in_(self, done=True):
        with self.store.connect() as db:
            history_store.save(db, 'work', {}, NOW.isoformat(), 10, NOW.isoformat(), done, 365)
            db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES('first_import:work',?)", (NOW.isoformat(),))

    def model(self, items, seen=None, review=None):
        """A model: EXTRACT gets items (with "message" filled in from the H-number of the message that has the quote),
        REVIEW gets review(prompt)."""
        def reply(prompt, thinking=None):
            if prompt.startswith('Each note below was made'):  # the check of the new notes: nothing wrong
                self.checks.append((prompt, thinking))
                return json.dumps({f'N{n}': {'private': False, 'right': True} for n in range(1, 60)})
            if seen is not None:
                seen.append(prompt)
            if thinking:
                self.thinking.append((prompt[:40], thinking))
            if prompt.startswith('Below are older messages'):
                out = []
                for it in items:
                    found = re.search(r'H(\d+) \|[^\n]*\n<<<[^\n]*' + re.escape(it['quote'][:20]), prompt)
                    if found:
                        out.append({'message': 'H' + found.group(1), 'area': 'work', 'holds_for': it.get('about') or 'everyone', 'because': it['quote'], 'is_about': 'them', **it})
                return json.dumps({'items': out})
            return json.dumps({'rules': [], 'ended': [], 'removed': [], **(review(prompt) if review else {})})  # each note as it is
        return reply

    @staticmethod
    def listed(prompt):
        """{N-number: its line} of the notes a REVIEW prompt lists."""
        return dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))

    def learn(self, ask):
        return history_notes.run(self.store, CONFIG['accounts'], ['work'], {ME}, 'October 16, 2026', ask)

    def facts(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT id,text,kind,fact_kind,source,side,scope,quote,decision_id FROM facts WHERE removed_at IS NULL ORDER BY id')]

    def test_decision_keeps_the_alternative_and_condition_in_one_editable_fact(self):
        choice = 'We chose rail over air because freight stays under budget while volumes are low.'
        self.mail(120, choice)
        self.learn(self.model([dict(kind='fact', text=choice, quote=choice)]))
        self.assertEqual([(choice, choice.rstrip('.'))], [(f['text'], f['quote']) for f in self.facts()])

    def test_the_prompt_says_where_the_messages_begin(self):
        # what OpenAI may keep between calls (prompt_cut): the same start in every call of a day, and not a word changed
        for n in range(history_notes.BATCH_MESSAGES + 4):
            self.mail(20 + n, f'I only send contracts {{as}} PDF, never as Word files, number {n}. ' + 'The rest of a long message. ' * 60)
        seen = []
        self.learn(self.model([], seen))
        self.assertGreater(len(seen), 1)
        start, = {prompt[:prompt.fixed] for prompt in seen}
        self.assertGreater(len(start), 5000)  # over the 1,024 tokens OpenAI keeps at least
        for prompt in seen:
            messages = prompt[prompt.fixed:]
            self.assertTrue(messages.startswith('H'))
            self.assertEqual(prompt, history_notes.EXTRACT.format(today='October 16, 2026', per=history_notes.PER_BATCH, messages=messages, private=history_notes.PRIVATE))

    def test_due_only_after_history_and_live_sync_and_once(self):
        self.mail(20, 'I only send contracts as PDF, never as Word files.')
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, CONFIG['accounts'], CONFIG), [])
        self.in_(done=False)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, CONFIG['accounts'], CONFIG), [])
        self.in_()
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, CONFIG['accounts'], CONFIG), ['work'])
            self.assertEqual(history_notes.due(db, CONFIG['accounts'], {**CONFIG, 'history_notes': False}), [])
            history_notes.mark_read(db, ['work'], {'items': [], 'read': 3})
            self.assertEqual(history_notes.due(db, CONFIG['accounts'], CONFIG), [])

    def test_keeps_the_owners_own_words_with_their_day(self):
        event = self.mail(200, 'Hi Pat, we always invoice on the first working day of the month, net 30. Thanks')
        self.mail(100, 'We always invoice weekly and charge a 5% late fee.', mine=False)  # someone else's words
        seen = []
        found = self.learn(self.model([
            {'kind': 'preference', 'text': 'You invoice on the first working day of the month, net 30.',
             'quote': 'we always invoice on the first working day of the month, net 30'},
            {'kind': 'rule', 'text': 'You charge a 5% late fee.', 'quote': 'We always invoice weekly and charge a 5% late fee'}], seen=seen))
        self.assertEqual(found['read'], 1)
        self.assertNotIn('late fee', seen[0])
        [fact] = self.facts()
        self.assertEqual((fact['text'], fact['kind'], fact['fact_kind'], fact['source'], fact['side'], fact['scope']),
                         ('You invoice on the first working day of the month, net 30.', 'fact', 'preference', 'history:email', 'work', 'area'))
        self.assertEqual(fact['decision_id'], f"history:{(NOW - dt.timedelta(days=200)).date()}:{event}")
        self.assertEqual(fact['quote'], 'we always invoice on the first working day of the month, net 30')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)  # never a to-do

    def test_newer_live_mail_is_read_too_and_ends_an_older_note(self):
        self.mail(200, 'Hi Pat, our deposit is 30 percent on every kitchen renovation. Thanks')
        self.mail(5, 'Our deposit is 40 percent on every kitchen renovation now.', history=False)  # live: only checked against
        self.mail(150, 'Patricia handles every supplier payment and bank transfer for us, always has.')
        self.mail(3, 'Morgan handles every supplier payment and bank transfer for us from this month on.', history=False)
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Morgan handles every supplier payment now.','d1',?,'fact')", (NOW.isoformat(),))
        seen = []
        found = self.learn(self.model([
            {'kind': 'fact', 'text': 'Your deposit is 30 percent on every kitchen renovation.', 'quote': 'our deposit is 30 percent on every kitchen renovation'},
            {'kind': 'fact', 'text': 'Your deposit is 40 percent on every kitchen renovation.', 'quote': 'Our deposit is 40 percent on every kitchen renovation'},
            {'kind': 'responsibility', 'text': 'Patricia handles every supplier payment.', 'quote': 'Patricia handles every supplier payment and bank transfer for us'}],
            review=lambda prompt: {'rules': [], 'ended': [k for k, v in self.listed(prompt).items() if 'Patricia' in v]}, seen=seen))
        self.assertIn('40 percent', seen[0])  # the owner's newer synced mail is read too (it was once only checked against)
        self.assertEqual(found['dropped'].get('superseded'), 1)  # another number later: code alone ends it
        self.assertIn('newer, ', seen[1])  # the review turn reads the later message under the note
        self.assertIn('Morgan handles every supplier payment and bank transfer for us from this month on', seen[1])
        self.assertIn('on Learning', seen[1])
        self.assertEqual(found['dropped'].get('newer_evidence'), 1)
        self.assertEqual([f['text'] for f in self.facts() if f['source']], ['Your deposit is 40 percent on every kitchen renovation.'])
        with self.store.connect() as db:
            db.execute("DELETE FROM facts WHERE source LIKE 'history:%'")

    def test_of_two_notes_on_one_thing_the_newer_is_kept_with_its_own_words_and_day(self):
        self.mail(140, 'Our office closes at 5 on Fridays, all year.')
        newer = self.mail(60, 'From now on our office closes at 4 on Fridays.')
        self.learn(self.model([{'kind': 'fact', 'text': 'Your office closes at 5 on Fridays.', 'quote': 'Our office closes at 5 on Fridays'},
                               {'kind': 'fact', 'text': 'Your office closes at 4 on Fridays.', 'quote': 'our office closes at 4 on Fridays'}]))
        [fact] = self.facts()
        self.assertEqual((fact['text'], fact['quote']), ('Your office closes at 4 on Fridays.', 'our office closes at 4 on Fridays'))
        self.assertEqual(fact['decision_id'], f"history:{(NOW - dt.timedelta(days=60)).date()}:{newer}")

    def test_a_note_that_says_more_than_its_quote_or_quotes_no_one_goes(self):
        self.mail(100, 'I prefer calls before 10 in the morning, please.')
        self.learn(self.model([
            {'kind': 'preference', 'text': 'You prefer calls before 10, or after 4 on Fridays.', 'quote': 'I prefer calls before 10 in the morning'},
            {'kind': 'preference', 'text': 'You prefer email.', 'quote': 'I prefer email for everything always'}]))
        self.assertEqual(self.facts(), [])

    def test_quoted_mail_below_is_not_the_owners(self):
        self.mail(100, 'Sounds good, see you then.\n\nOn Mon, Pat wrote:\n> We always pay suppliers within 7 days of the invoice.')
        self.learn(self.model([{'kind': 'rule', 'text': 'You pay suppliers within 7 days.', 'quote': 'We always pay suppliers within 7 days'}]))
        self.assertEqual(self.facts(), [])

    def test_one_clients_deal_stays_theirs_only_when_the_owners_words_say_so(self):
        self.mail(120, 'Walter, for you we bill quarterly in advance instead of monthly.', to='Walter Client <walter@client.example>')
        self.mail(110, 'Walter, we send every report as a PDF attachment.', to='Walter Client <walter@client.example>')
        self.mail(100, 'We waive the setup fee for the Clients only, this year.', to='Pat Colleague <pat@acme.example>')
        self.learn(self.model([
            {'kind': 'fact', 'text': 'Walter Client is billed quarterly in advance.', 'quote': 'for you we bill quarterly in advance instead of monthly', 'holds_for': 'Walter Client'},
            {'kind': 'preference', 'text': 'You send every report as a PDF attachment.', 'quote': 'we send every report as a PDF attachment', 'because': 'we send every report'},
            {'kind': 'fact', 'text': 'The setup fee is waived for the Clients.', 'quote': 'We waive the setup fee for the Clients only', 'holds_for': 'the Clients'}]))
        facts = {f['text']: f for f in self.facts()}
        self.assertEqual(facts['Walter Client is billed quarterly in advance.']['scope'], 'with:' + WALTER)
        # told to one client only: it stays with them, whatever the model reads into it (only who heard it widens a note)
        self.assertEqual(facts['You send every report as a PDF attachment.']['scope'], 'with:' + WALTER)
        self.assertEqual(facts['The setup fee is waived for the Clients.']['scope'], 'with:' + WALTER)  # "for the Clients only": the one Client
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT node_id,by FROM fact_about").fetchall()[0][:], (WALTER, 'history'))

    def test_said_to_one_person_with_nothing_general_stays_theirs_and_no_one_unknown_gets_it(self):
        self.mail(100, 'Walter, your invoices go out on the 15th.', to='Walter Client <walter@client.example>')
        self.mail(90, 'Zed, your reports come as a spreadsheet.', to='Zed Unknown <zed@nowhere.example>')
        self.mail(80, 'Walter, the shared folder link changes each quarter.', to='Walter Client <walter@client.example>, Pat Colleague <pat@acme.example>')
        found = self.learn(self.model([
            {'kind': 'fact', 'text': 'Invoices go out on the 15th.', 'quote': 'your invoices go out on the 15th', 'because': 'we do this for every client'},
            {'kind': 'fact', 'text': 'Reports come as a spreadsheet.', 'quote': 'your reports come as a spreadsheet', 'holds_for': ''},
            {'kind': 'fact', 'text': 'The shared folder link changes each quarter.', 'quote': 'the shared folder link changes each quarter'}]))
        facts = {f['text']: f['scope'] for f in self.facts()}
        # a client among who heard it: never everyone's
        self.assertEqual(facts, {'Invoices go out on the 15th.': 'with:' + WALTER, 'The shared folder link changes each quarter.': 'with:' + WALTER})
        self.assertEqual(found['dropped'].get('no_one_to_keep_it_to'), 1)

    def test_several_recipients_alone_never_make_it_general(self):
        self.mail(100, 'Your invoices go out on the 15th.', to='Walter Client <walter@client.example>, Wendy Client <wendy@client.example>')
        self.mail(90, 'The yard gate code changes on the first.', to='Pat Colleague <pat@acme.example>, Lee Colleague <lee@acme.example>')
        self.learn(self.model([
            {'kind': 'fact', 'text': 'Invoices go out on the 15th.', 'quote': 'Your invoices go out on the 15th', 'because': 'words the owner never wrote'},
            {'kind': 'fact', 'text': 'The yard gate code changes on the first.', 'quote': 'The yard gate code changes on the first', 'because': 'words the owner never wrote'}]))
        facts = {f['text']: f['scope'] for f in self.facts()}
        self.assertEqual(facts['Invoices go out on the 15th.'], 'with:' + WALTER)  # two people at one customer: still theirs
        self.assertEqual(facts['The yard gate code changes on the first.'], 'area')  # the owner's own colleagues only
        self.assertFalse(history_notes.told_widely('a@client.example, b@other.example, pat@acme.example', {'acme.example'}))

    def test_a_named_colleagues_duty_is_kept_in_its_area_without_a_graph_page(self):
        self.mail(90, 'Pat, from now on the supplier invoices are yours, every week.')
        self.learn(self.model([{'kind': 'responsibility', 'text': 'Pat handles the supplier invoices every week.',
                                'quote': 'the supplier invoices are yours, every week', 'does_it': 'Pat', 'holds_for': 'Pat'}]))
        self.assertEqual([(f['text'], f['scope']) for f in self.facts()], [('Pat handles the supplier invoices every week.', 'area')])

    def test_two_notes_from_one_stretch_of_a_message_are_one(self):
        said = 'Re: work\nPat does the estimates. Site visits are Tuesdays and Thursdays. See you.'
        note = lambda text, quote: {'text': text, 'quote': quote, 'event_id': 7, 'area': 'work', 'about': '', 'said': said}
        kept, gone = history_notes.one_stretch([note('Pat does the estimates.', 'Pat does the estimates'),
                                                note('Site visits are Tuesdays and Thursdays.', 'Site visits are Tuesdays and Thursdays')])
        self.assertEqual((gone, [k['text'] for k in kept]), (1, ['Pat does the estimates. Site visits are Tuesdays and Thursdays.']))
        self.assertEqual(kept[0]['quote'], 'Pat does the estimates. Site visits are Tuesdays and Thursdays')

    def test_who_it_holds_for_is_read_by_meaning_and_one_partys_deal_stays_theirs_also_told_to_a_colleague(self):
        self.mail(100, "For Walter we'll skip the deposit and invoice each piece net 30 once it's delivered.")
        self.mail(90, 'Please say no: our hulls are for lessons, and nobody gets taken out just for the ride.')
        self.mail(80, "Walter, that arrangement is yours and nobody else's.", to='Walter Client <walter@client.example>')
        self.learn(self.model([
            {'kind': 'fact', 'text': 'You skip the deposit and invoice net 30 after delivery.', 'quote': "we'll skip the deposit and invoice each piece net 30",
             'holds_for': 'Walter', 'because': "For Walter we'll skip the deposit"},
            {'kind': 'rule', 'text': 'Your hulls are for lessons, never for rides.', 'quote': 'our hulls are for lessons, and nobody gets taken out just for the ride'},
            {'kind': 'fact', 'text': 'That arrangement is for Walter only.', 'quote': "that arrangement is yours and nobody else's", 'holds_for': 'everyone', 'because': 'that arrangement is for everyone'}]))
        facts = {f['text']: f['scope'] for f in self.facts()}
        self.assertEqual(facts['You skip the deposit and invoice net 30 after delivery.'], 'with:' + WALTER)  # told to a colleague, still Walter's
        self.assertEqual(facts['Your hulls are for lessons, never for rides.'], 'area')
        self.assertEqual(facts['That arrangement is for Walter only.'], 'with:' + WALTER)  # "everyone" with words the owner never wrote

    def test_the_owners_own_time_or_firm_is_never_an_arrangement_with_them(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('org:acme.example','org','Acme',1,0,'{}')")
        self.mail(100, 'Walter, I keep Mondays free, the shop is closed.', to='Walter Client <walter@client.example>')
        self.mail(90, 'Walter, our crew never works after dark.', to='Walter Client <walter@client.example>')
        self.learn(self.model([
            {'kind': 'preference', 'text': 'You keep Mondays free.', 'quote': 'I keep Mondays free, the shop is closed', 'holds_for': 'you'},
            {'kind': 'rule', 'text': 'Your crew never works after dark.', 'quote': 'our crew never works after dark', 'holds_for': 'Acme'}]))
        self.assertEqual(sorted(f['scope'] for f in self.facts()), ['with:' + WALTER, 'with:' + WALTER])  # with who heard it, never with the owner's firm

    def test_what_the_owner_tells_an_outsider_about_themselves_is_never_on_that_persons_page(self):
        """Mail to someone outside: the owner's pitch about their own product or a line about their family is not the
        recipient's: it is the owner's own, in its area; their price is theirs, also when the answer leaves the filing
        out or says it in words other than the fixed value (never general then)."""
        self.side(WALTER, 'work')
        self.mail(100, 'Hi Walter, our app has a desktop version for every platform, and my daughter loves counting games.',
                  to='Walter Client <walter@client.example>')
        self.mail(90, 'Walter, for you the yearly plan stays at 300 euros, as agreed, and the setup fee is waived.', to='Walter Client <walter@client.example>')
        found = self.learn(self.model([
            {'kind': 'fact', 'text': 'Your app has a desktop version for every platform.', 'quote': 'our app has a desktop version for every platform', 'is_about': 'owner'},
            {'kind': 'fact', 'text': 'Your daughter loves counting games.', 'quote': 'my daughter loves counting games', 'is_about': 'owner', 'area': 'personal'},
            {'kind': 'fact', 'text': 'Walter Client pays 300 euros for the yearly plan.', 'quote': 'for you the yearly plan stays at 300 euros', 'holds_for': 'Walter Client', 'is_about': None},
            {'kind': 'fact', 'text': 'Walter Client has the setup fee waived.', 'quote': 'the setup fee is waived', 'holds_for': 'Walter Client', 'is_about': 'oui'}]))
        self.assertEqual(sorted((f['text'], f['scope'], f['side']) for f in self.facts()),
                         [('Walter Client has the setup fee waived.', 'with:' + WALTER, 'work'),
                          ('Walter Client pays 300 euros for the yearly plan.', 'with:' + WALTER, 'work'),
                          ('Your app has a desktop version for every platform.', 'area', 'work'),
                          ('Your daughter loves counting games.', 'area', 'personal')], found)
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT node_id FROM fact_about WHERE by='history'")], [WALTER, WALTER])

    def test_the_owners_own_note_told_to_someone_is_as_private_as_they_are_and_stays_with_them_when_unknown(self):
        """A work-marked note about the owner told to a Personal person becomes the owner's own Personal fact; told to
        someone whose side isn't known it stays where it was, never general."""
        note = [{'kind': 'fact', 'text': 'Your shop opens at nine.', 'quote': 'our shop opens at nine', 'is_about': 'owner'}]
        self.mail(100, 'Walter, our shop opens at nine, see you there.', to='Walter Client <walter@client.example>')
        self.learn(self.model(note))
        self.assertEqual([(f['scope'], f['side']) for f in self.facts()], [('with:' + WALTER, 'work')])  # side not known
        with self.store.connect() as db:
            db.execute('DELETE FROM fact_about')
            db.execute('DELETE FROM facts')
        self.side(WALTER, 'personal')
        self.mail(90, 'Walter, our shop opens at nine on Saturdays too.', to='Walter Client <walter@client.example>')
        self.learn(self.model([{**note[0], 'quote': 'our shop opens at nine on Saturdays'}]))
        self.assertIn(('area', 'personal'), [(f['scope'], f['side']) for f in self.facts()])

    def side(self, node, side):
        with self.store.connect() as db:
            db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps({'side': side}), node))

    def test_a_short_english_quote_gets_the_full_check_and_a_long_foreign_one_its_numbers(self):
        self.assertFalse(history_notes.supported(
            'You require everyone to take your belay check with a staff member and a new check after 12 months away.',
            'No, more than 12 months away means a new check'))
        self.assertTrue(history_notes.supported('A new check after 12 months away.', 'No, more than 12 months away means a new check'))
        self.assertTrue(history_notes.supported('You refund within 30 days.', 'Wir erstatten den vollen Betrag innerhalb von 30 Tagen zurück, ohne Rückfragen und ohne Gebühren für unsere Kunden'))
        self.assertTrue(history_notes.supported('You refund within 30 days.', '30日以内に全額を返金します'))

    def test_a_note_that_says_him_or_her_names_who_from_its_message_or_is_dropped(self):
        self.mail(300, 'Bertrand needs a ride to the clinic. I go with him on Tuesdays at 15:45.')
        self.mail(200, 'Lucie and Bertrand both asked. I go with him on Fridays.')
        self.mail(100, 'Send the signed form back by Friday, it goes to the court.')
        self.mail(50, 'Marisa, she files all warranty claims from now on.')
        found = self.learn(self.model([
            {'kind': 'preference', 'text': 'You go with him every Tuesday at 15:45.', 'quote': 'I go with him on Tuesdays at 15:45'},
            {'kind': 'preference', 'text': 'You go with him on Fridays.', 'quote': 'I go with him on Fridays'},
            {'kind': 'rule', 'text': 'It always goes to the court.', 'quote': 'it goes to the court'},
            {'kind': 'rule', 'text': 'You have Marisa file all warranty claims.', 'quote': 'she files all warranty claims'}]))
        self.assertEqual(sorted(f['text'] for f in self.facts()), ['You go with Bertrand every Tuesday at 15:45.', 'You have Marisa file all warranty claims.'], found['dropped'])
        self.assertEqual(found['dropped'].get('no_referent'), 2, found['dropped'])

    def test_parts_of_one_rule_become_one_note_each_clause_from_its_own_quote(self):
        notes = [{'text': 'You focus on collecting client reviews this year.', 'quote': 'this year we focus on collecting client reviews',
                  'about': '', 'area': 'work', 'at': '2026-01-01', 'said': 'x\nthis year we focus on collecting client reviews'},
                 {'text': 'You aim for 120 reviews by year end.', 'quote': 'the target is 120 reviews by year end',
                  'about': '', 'area': 'work', 'at': '2026-02-01', 'said': 'y\nthe target is 120 reviews by year end'}]
        kept, gone = history_notes.consolidated(notes, notes, {'rules': [
            {'text': 'You focus on collecting client reviews this year, and you aim for 120 reviews by year end.', 'from': ['N1', 'N2']}]})
        self.assertEqual((gone, [k['text'] for k in kept]), (1, ['You focus on collecting client reviews this year, and you aim for 120 reviews by year end.']))
        self.assertEqual([q for q, _ in kept[0]['parts']], [n['quote'] for n in notes])
        kept, gone = history_notes.consolidated(notes, notes, {'rules': [
            {'text': 'You focus on collecting client reviews, and you pay staff a bonus for 120 reviews by year end.', 'from': ['N1', 'N2']}]})
        self.assertNotIn('bonus', ' '.join(k['text'] for k in kept))  # a clause no quote says: not taken

    def test_the_owners_own_way_told_to_one_colleague_holds_for_everyone_and_their_duties_stay_theirs(self):
        self.mail(100, "Pat, please don't forward non-urgent client mail on Sundays. I read it Monday.")
        self.mail(90, 'Pat, from now on you handle all the supplier invoices.')
        found = self.learn(self.model([
            {'kind': 'preference', 'text': 'You read non-urgent client mail on Mondays, not Sundays.', 'quote': "don't forward non-urgent client mail on Sundays. I read it Monday", 'holds_for': 'Pat Colleague'},
            {'kind': 'responsibility', 'text': 'Pat handles all the supplier invoices.', 'quote': 'you handle all the supplier invoices', 'holds_for': 'Pat Colleague'},
            {'kind': 'responsibility', 'text': 'You chase all the supplier invoices.', 'quote': 'you handle all the supplier invoices', 'holds_for': 'Pat Colleague'}]))
        facts = {f['text']: f['scope'] for f in self.facts()}
        self.assertEqual(facts['You read non-urgent client mail on Mondays, not Sundays.'], 'area', found['dropped'])
        self.assertNotEqual(facts.get('Pat handles all the supplier invoices.'), 'area')
        self.assertNotEqual(facts.get('You chase all the supplier invoices.'), 'area')  # a duty told to them: never the owner's for everyone
        self.mail(80, 'Walter, you get the first look at every new design.', to='Walter Client <walter@client.example>')
        self.learn(self.model([{'kind': 'fact', 'text': 'Walter gets the first look at every new design.', 'quote': 'you get the first look at every new design', 'holds_for': 'Kasper Jansen'}]))
        self.assertEqual({f['text']: f['scope'] for f in self.facts()}['Walter gets the first look at every new design.'], 'with:' + WALTER)  # a name the message never says  # theirs (here no Graph page, so not kept)

    def test_a_note_that_says_more_than_its_quote_keeps_what_the_quote_says(self):
        self.mail(100, 'Custom cakes need three days notice and we always ask a deposit up front.')
        self.mail(90, 'We open at seven sharp.')
        self.mail(80, 'Thanks for the flowers, they look lovely.')
        found = self.learn(self.model([
            {'kind': 'rule', 'text': 'Custom cakes need three days notice, and you never bake on Sundays for weddings.', 'quote': 'Custom cakes need three days notice'},
            {'kind': 'fact', 'text': 'You open at seven, and the shop sells sourdough rye loaves daily.', 'quote': 'We open at seven sharp'},
            {'kind': 'preference', 'text': 'You buy peonies for the shop window every Friday.', 'quote': 'Thanks for the flowers, they look lovely'}]))
        self.assertEqual(sorted(f['text'] for f in self.facts()), ['Custom cakes need three days notice.', 'You open at seven.'])
        self.assertEqual(found['dropped'].get('more_than_quote'), 1)

    def test_a_work_rule_whose_reason_is_personal_joins_its_personal_sibling_as_personal(self):
        notes = [{'text': 'You keep Sundays for family and take no clinic calls.', 'quote': 'Sundays are for family, no clinic calls',
                  'about': '', 'area': 'personal', 'at': '2026-01-01', 'said': 'x\nSundays are for family, no clinic calls'},
                 {'text': 'You read non-urgent client mail on Mondays, not Sundays.', 'quote': "please don't forward non-urgent client mail on Sundays. I read it Monday",
                  'about': '', 'area': 'work', 'at': '2026-02-01', 'said': "y\nplease don't forward non-urgent client mail on Sundays. I read it Monday"}]
        kept, gone = history_notes.consolidated(notes, notes, {'rules': [
            {'text': 'You keep Sundays for family and take no clinic calls; you read non-urgent client mail on Mondays, not Sundays.', 'from': ['N1', 'N2']}]})
        self.assertEqual((gone, [(k['area'], len(k['parts'])) for k in kept]), (1, [('personal', 2)]))
        kept, gone = history_notes.consolidated(notes, notes, {'rules': [{'text': 'You keep Sundays for family and take no clinic calls.', 'from': ['N1', 'N2']}]})
        self.assertEqual(gone, 0)  # a poorer rewrite never drops the work note into Personal

    def test_a_you_that_means_who_heard_it_becomes_their_name_and_holds_with_them(self):
        self.mail(100, 'Walter, el recuento semanal de entregas es tuyo a partir de ahora, cada lunes por la mañana sin falta.', to='Walter Client <walter@client.example>')
        self.mail(90, 'Walter, you keep your own copy of the delivery list.', to='Walter Client <walter@client.example>')
        found = self.learn(self.model([
            {'kind': 'responsibility', 'text': 'You send the weekly delivery count.', 'quote': 'el recuento semanal de entregas es tuyo a partir de ahora, cada lunes por la mañana sin falta', 'does_it': 'Walter', 'holds_for': 'everyone', 'because': None},
            {'kind': 'responsibility', 'text': 'You keep your own copy of the delivery list.', 'quote': 'you keep your own copy of the delivery list', 'does_it': 'Walter'}]))
        self.assertEqual(found['dropped'].get('says_you_for_them'), 1, found['dropped'])
        self.assertEqual([(f['text'], f['scope']) for f in self.facts()], [('Walter sends the weekly delivery count.', 'with:' + WALTER)])

    def test_a_mailbox_of_short_messages_gets_its_turns(self):
        self.assertEqual([len(b) for b in history_notes.batches([{'text': 'x' * 150}] * 39)], [20, 19])
        self.assertEqual([len(b) for b in history_notes.batches([{'text': 'x' * 150}] * 84)][:4], [history_notes.PER_BATCH] * 4)  # never more than a turn's notes
        self.assertEqual(len(history_notes.batches([{'text': 'x' * 2000}] * 30)), 8)  # long ones: by size

    def test_a_removed_note_that_said_more_still_never_comes_back(self):
        with self.store.connect() as db:
            fid = history_fact(db, 'You are in confidential talks to lease the old Hartwell store for a second studio at $4,200 a month on five years.', False, False, 1, '2026-01-01', 'x', 'work')
            db.execute("UPDATE facts SET removed_at='2026-02-01' WHERE id=?", (fid,))
        self.mail(100, "I'm trying to lease the old Hartwell hardware store for a second studio.")
        found = self.learn(self.model([{'kind': 'priority', 'text': 'You are trying to lease the old Hartwell hardware store for a second studio.',
                                        'quote': "I'm trying to lease the old Hartwell hardware store for a second studio"}]))
        self.assertEqual(found['dropped'].get('forgotten'), 1)

    def test_the_owners_firm_by_their_address_is_the_owner(self):
        self.mail(100, 'Walter, at Acme we never work after dark.', to='Walter Client <walter@client.example>')
        self.learn(self.model([{'kind': 'rule', 'text': 'You never work after dark.', 'quote': 'at Acme we never work after dark', 'holds_for': 'Acme Plumbing'}]))
        self.assertEqual([f['scope'] for f in self.facts()], ['with:' + WALTER])  # never an arrangement with their own firm; told to a client, it stays theirs

    def test_one_rewrite_turn_keeps_each_rule_once_with_one_messages_words(self):
        self.mail(300, 'We never take a saw or a pry bar to anyone\'s house; a contractor gets that job.')
        self.mail(200, 'We don\'t do cutouts in walls or roofs; I send homeowners to Lazlo.')
        self.mail(150, 'Our honey is warmed to 105 at most and only coarsely strained.')
        self.mail(100, 'We keep it raw: never above 105, never fine-filtered, and every jar is our own bees.')
        self.mail(90, 'Thursday evenings are choir for me, I never miss it.')
        seen = []

        def consolidate(prompt):
            notes = dict(re.findall(r'\n?(N\d+) \([^)]*\): <<<([^\n]*)>>>', prompt))
            ids = lambda *words: [k for k, v in notes.items() if any(w in v for w in words)]
            return {'rules': [{'text': "You don't do cutouts in walls or roofs and send homeowners to Lazlo.", 'from': ids('pry bar', 'cutouts')},
                              {'text': 'You keep it raw: never above 105, never fine-filtered, and every jar is your own bees.', 'from': ids('105')},
                              {'text': 'You never miss choir on Thursday evenings.', 'from': ids('choir')}]}
        found = self.learn(self.model([
            {'kind': 'rule', 'text': "You never take a saw or pry bar to anyone's house.", 'quote': "We never take a saw or a pry bar to anyone's house"},
            {'kind': 'rule', 'text': "You don't do cutouts in walls or roofs and send homeowners to Lazlo.", 'quote': "We don't do cutouts in walls or roofs; I send homeowners to Lazlo"},
            {'kind': 'rule', 'text': 'Your honey is warmed to 105 at most and only coarsely strained.', 'quote': 'Our honey is warmed to 105 at most and only coarsely strained'},
            {'kind': 'rule', 'text': 'You keep honey raw, never above 105, never fine-filtered, every jar your own bees.',
             'quote': 'We keep it raw: never above 105, never fine-filtered, and every jar is our own bees'},
            {'kind': 'preference', 'text': 'You never miss choir on Thursday evenings.', 'quote': 'Thursday evenings are choir for me, I never miss it', 'area': 'personal'}],
            review=consolidate, seen=seen))
        facts = sorted((f['text'], f['quote']) for f in self.facts())
        self.assertEqual(facts, sorted([
            ("You don't do cutouts in walls or roofs and send homeowners to Lazlo.", "We don't do cutouts in walls or roofs; I send homeowners to Lazlo"),
            ('You keep honey raw, never above 105, never fine-filtered, every jar your own bees.', 'We keep it raw: never above 105, never fine-filtered, and every jar is our own bees'),
            ('You never miss choir on Thursday evenings.', 'Thursday evenings are choir for me, I never miss it')]))
        self.assertEqual(found['dropped'].get('same_meaning'), 2)  # a rewrite poorer than its richest note: that note stays as it is
        self.assertEqual(sum(p.startswith('Below are notes an assistant keeps') for p in seen), 1)  # one review turn, no more

    def test_a_rewrite_that_puts_a_note_in_two_rules_or_joins_areas_or_people_is_not_taken(self):
        notes = [{'text': 'You keep Mondays free.', 'quote': 'I keep Mondays free', 'about': '', 'area': 'personal', 'at': '1'},
                 {'text': 'You take no meetings on Mondays.', 'quote': 'no meetings on Mondays', 'about': '', 'area': 'work', 'at': '2'},
                 {'text': 'Walter pays net 30.', 'quote': 'you pay net 30', 'about': 'Walter', 'area': 'work', 'at': '3'},
                 {'text': 'Customers pay net 30.', 'quote': 'customers pay net 30', 'about': '', 'area': 'work', 'at': '4'}]
        self.assertIsNone(history_notes.consolidated(notes, notes, {'rules': [{'text': 'x', 'from': ['N1', 'N2']}, {'text': 'y', 'from': ['N2']}]}))
        self.assertIsNone(history_notes.consolidated(notes, notes, {'nope': []}))
        kept, gone = history_notes.consolidated(notes, notes, {'rules': [{'text': 'You keep Mondays free.', 'from': ['N1', 'N2']},
                                                                          {'text': 'Everyone pays net 30.', 'from': ['N3', 'N4']}]})
        self.assertEqual(gone, 1)  # Mondays stay apart (two areas); Walter's net 30 is the rule for everyone, which covers him
        self.assertEqual([n['text'] for n in kept], ['You keep Mondays free.', 'You take no meetings on Mondays.', 'Customers pay net 30.'])
        notes[2] = dict(notes[2], text='Walter pays net 45.', quote='you pay net 45')
        kept, gone = history_notes.consolidated(notes, notes, {'rules': [{'text': 'Everyone pays net 30.', 'from': ['N3', 'N4']}]})
        self.assertEqual(gone, 0)  # terms of his own: never folded into the rule for everyone
        kept, gone = history_notes.consolidated(notes, notes, {'rules': [{'text': 'x', 'from': ['N3', 'N4']}, {'text': 'y', 'from': ['N1', 'N2']}]})
        self.assertEqual(gone, 0)

    def test_the_same_private_terms_with_two_people_never_become_a_rule_for_everyone(self):
        notes = [{'kind': 'rule', 'text': 'Jules gets 10% off every order.', 'quote': 'you get 10% off every order', 'about': 'Jules', 'node': 'n1', 'scope': 'with:n1', 'area': 'work', 'at': '1'},
                 {'kind': 'rule', 'text': 'Ben gets 10% off every order.', 'quote': 'you get 10% off every order', 'about': 'Ben', 'node': 'n2', 'scope': 'with:n2', 'area': 'work', 'at': '2'}]
        kept, gone = history_notes.consolidated(notes, notes, {'rules': [{'text': 'Everyone gets 10% off every order.', 'from': ['N1', 'N2']}]})
        self.assertEqual(gone, 0)  # said in two private conversations: each stays with its own person, never widened
        self.assertEqual([history_notes.scope_of(n) for n in kept], ['with:n1', 'with:n2'])

    def test_one_persons_copy_of_a_rule_for_everyone_goes_and_their_own_terms_stay(self):
        current = [{'id': 1, 'text': 'Every booking needs a 30% deposit to confirm.', 'scope': 'area'}]
        items = [{'text': "Priya's booking needs a 30% deposit to confirm.", 'scope': 'with:n1'},
                 {'text': "Lena's booking needs a 20% deposit to confirm.", 'scope': 'with:n2'}]
        kept, gone = history_notes.covered(items, current)
        self.assertEqual((gone, [k['text'] for k in kept]), (1, ["Lena's booking needs a 20% deposit to confirm."]))

    def test_over_the_bound_the_richest_messages_are_read_across_all_of_history(self):
        self.mail(600, 'Our minimum fee is 300 for every project, always, unless the board says otherwise.')
        for n in range(history_notes.MAX_MESSAGES + 20):
            self.mail(500 - n, f'Thanks, see you then, talk soon friend number {n}.')
        with self.store.connect() as db:
            rows = history_notes.own_history(db, ['work'], {ME})
        self.assertEqual(len(rows), history_notes.MAX_MESSAGES)
        self.assertIn('minimum fee', rows[-1]['text'])  # the oldest, but the one that says how the owner works

    def test_the_newer_wins_and_a_removed_note_never_comes_back(self):
        self.mail(300, 'Our retainer is $1,000 a month for every client, billed upfront.')
        self.mail(30, 'Heads up: our retainer is $1,500 a month for every client from now on.')
        self.mail(200, 'I never take meetings on Friday afternoons, that is family time.')
        with self.store.connect() as db:
            gone = history_fact(db, 'You never take meetings on Friday afternoons.', False, True, 1, '2026-01-01', 'I never take meetings on Friday afternoons', 'personal')
            db.execute('UPDATE facts SET removed_at=? WHERE id=?', (NOW.isoformat(), gone))
        self.learn(self.model([
            {'kind': 'fact', 'text': 'Your retainer is $1,000 a month for every client.', 'quote': 'Our retainer is $1,000 a month for every client'},
            {'kind': 'fact', 'text': 'Your retainer is $1,500 a month for every client.', 'quote': 'our retainer is $1,500 a month for every client'},
            {'kind': 'preference', 'text': 'You never take meetings on Friday afternoons.', 'quote': 'I never take meetings on Friday afternoons'}]))
        self.assertEqual([f['text'] for f in self.facts()], ['Your retainer is $1,500 a month for every client.'])  # the newer holds; the removed never comes back
        with self.store.connect() as db:
            db.execute('DELETE FROM facts')

    def test_one_rule_said_twice_in_other_words_is_kept_once(self):
        self.mail(300, 'Lettie, our tanks only ever hold beer with the Ironbark name on it.')
        self.mail(100, "Barrett, we don't brew under anyone else's label, ever. Point them to Fallow Field.")
        self.mail(90, 'Our delivery minimum is $400 per order for every account.')
        self.mail(80, 'Accounts order online through the portal, every order.')
        with self.store.connect() as db:
            history_fact(db, 'You see new customers at the brewery, never at their venue.', True, False, 1, '2026-01-01',
                         'We see new customers at the brewery, never at their venue', 'work')
        self.mail(70, 'I always meet a new account at our taproom, not at their place.')
        asked = []

        def review(prompt):  # one rule twice: the label rule says all of it; the taproom rule is on Learning already
            asked.append(prompt)
            notes = self.listed(prompt)
            ids = lambda *words: [k for k, v in notes.items() if any(w in v for w in words)]
            return {'rules': [{'text': "You don't brew beer under anyone else's label and point them to Fallow Field.", 'from': ids('Ironbark name', 'label')},
                              {'text': 'You see new customers at the brewery, never at their venue.', 'from': ids('taproom', 'brewery')}]}
        found = self.learn(self.model([
            {'kind': 'rule', 'text': 'Your tanks only ever hold beer with the Ironbark name.', 'quote': 'our tanks only ever hold beer with the Ironbark name on it'},
            {'kind': 'rule', 'text': "You don't brew beer under anyone else's label and point them to Fallow Field.",
             'quote': "we don't brew under anyone else's label, ever. Point them to Fallow Field"},
            {'kind': 'rule', 'text': 'Your delivery minimum is $400 per order.', 'quote': 'Our delivery minimum is $400 per order for every account'},
            {'kind': 'rule', 'text': 'Accounts order online through the portal.', 'quote': 'Accounts order online through the portal, every order'},
            {'kind': 'rule', 'text': 'You meet a new account at your taproom, not at their place.', 'quote': 'I always meet a new account at our taproom, not at their place'}],
            review=review))
        self.assertEqual(len(asked), 1)
        self.assertEqual({t for _, t in self.thinking}, {history_notes.REVIEW_THINKING})  # only the review turn sets its effort
        self.assertTrue(all(p.startswith('Below are notes an assistant keeps') for p, _ in self.thinking))
        self.assertIn('on Learning', asked[0])
        texts = [f['text'] for f in self.facts()]
        self.assertEqual(sorted(texts), sorted(['You see new customers at the brewery, never at their venue.', "You don't brew beer under anyone else's label and point them to Fallow Field.",
                                                'Your delivery minimum is $400 per order.', 'Accounts order online through the portal.']))
        self.assertEqual(found['dropped'].get('same_meaning'), 2)  # the one already on Learning stays as the owner sees it

    def test_area_by_meaning_and_personal_stays_out_of_the_team(self):
        self.mail(90, 'Wednesday afternoons are for my daughter, I keep them free every week.')
        found = self.learn(self.model([{'kind': 'preference', 'text': 'You keep Wednesday afternoons free for your daughter.',
                                      'quote': 'Wednesday afternoons are for my daughter, I keep them free', 'area': 'personal'}]))
        [fact] = self.facts()
        self.assertEqual((fact['side'], fact['scope']), ('personal', 'area'))
        self.assertEqual(len(found['items']), 1)
        with self.store.connect() as db:
            self.assertFalse(db.execute('SELECT 1 FROM facts WHERE 1=1 ' + team_learnings._FACT_FORMS[team_learnings._fact_form(db)]).fetchone())

    def test_every_model_call_counts_toward_the_budget(self):
        for n in range(80):
            self.mail(300 - n, f'Note {n}: we always ship orders from the warehouse within two days, said again in other words {n}. ' + 'x' * 400)
        note = [{'kind': 'rule', 'text': 'You ship orders from the warehouse within two days.', 'quote': 'we always ship orders from the warehouse within two days'}]
        seen = []
        found = self.learn(self.model(note, seen=seen))
        self.assertLessEqual(found['turns'], history_notes.MAX_TURNS)
        self.assertEqual(found['turns'], len(seen) + len(self.checks))
        self.assertTrue(seen[-1].startswith('Below are notes an assistant keeps'))  # the review turn has its place in the budget
        self.assertEqual(len(self.facts()), 1)
        with self.store.connect() as db:
            db.execute('DELETE FROM facts')
        budget, history_notes.MAX_TURNS = history_notes.MAX_TURNS, 4
        self.addCleanup(setattr, history_notes, 'MAX_TURNS', budget)
        seen = []
        self.learn(self.model(note, seen=seen))
        self.assertEqual(len(seen), 3)  # and one check
        self.assertEqual(len(self.facts()), 1)  # a smaller budget reads less, and still keeps what it found

    def test_the_most_telling_messages_are_picked_the_same_in_any_language(self):
        rules = ['Onze minimumprijs is 300 euro voor elk project, tenzij het bestuur anders beslist.',
                 '当店の最低料金はどの案件でも三百ユーロです。例外は理事会が決めたときだけです。']
        for at, rule in enumerate(rules):
            self.mail(600 - at, rule)
        for n in range(history_notes.MAX_MESSAGES + 20):
            self.mail(500 - n, f'Bedankt, tot dan, we spreken elkaar snel weer, vriend nummer {n}.' if n % 2 else f'ありがとうございます。ではまた近いうちにお話ししましょう、{n}番さん。')
        with self.store.connect() as db:
            rows = history_notes.own_history(db, ['work'], {ME})
        self.assertEqual(len(rows), history_notes.MAX_MESSAGES)
        read = ' '.join(r['text'] for r in rows)
        self.assertIn('minimumprijs', read)
        self.assertIn('最低料金', read)  # no digit and no spaces: its own words still tell it apart

    def test_the_pass_leaves_a_record_of_what_it_kept_and_what_it_set_aside(self):
        event = self.mail(100, 'I prefer calls before 10 in the morning, please.')
        self.mail(80, 'Thanks for the flowers, they look lovely.')
        found = self.learn(self.model([
            {'kind': 'preference', 'text': 'You prefer calls before 10 in the morning.', 'quote': 'I prefer calls before 10 in the morning'},
            {'kind': 'preference', 'text': 'You buy peonies for the shop window every Friday.', 'quote': 'Thanks for the flowers, they look lovely'}]))
        with self.store.connect() as db:
            history_notes.mark_read(db, ['work'], found)
            record = json.loads(db.execute("SELECT value FROM learning_state WHERE key='history_notes:work'").fetchone()[0])
        self.assertEqual((record['kept'], record['read'], record['turns']), (1, 2, 3))
        self.assertEqual((record['notes'][0]['events'], record['notes'][0]['fact']), ([event], self.facts()[0]['id']))
        self.assertEqual([(x['why'], x['text']) for x in record['set_aside']], [('more_than_quote', 'You buy peonies for the shop window every Friday.')])

    def test_small_first_passes_go_together_and_a_big_one_waits_for_its_own(self):
        accounts = CONFIG['accounts'] + [{'id': 'home', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal'},
                                         {'id': 'big', 'service': 'gmail', 'email': 'sam@big.example', 'boundary': 'work'}]
        self.mail(5, 'I only send contracts as PDF, never as Word files.')
        self.store.commit_page('big', {}, [{'account_id': 'big', 'source_id': f'big{n}', 'kind': 'gmail.message',
                                            'occurred_at': (NOW - dt.timedelta(days=n + 1)).isoformat(), 'title': 'Re: order',
                                            'body': f'Our invoices always go out on the first working day, number {n}.',
                                            'metadata': {'from': f'Sam Owner <{ME}>', 'to': 'kim@client.example', 'thread_id': f'b{n}', 'labels': ['SENT']},
                                            'deleted': False} for n in range(history_notes.FIRST_TOGETHER + 5)], history=True)
        ids = [a['id'] for a in accounts]
        with self.store.connect() as db:
            self.assertEqual(history_notes.first_together(db, ids, {ME}, accounts), ids[:2])  # the big one: a pass of its own
            self.assertEqual(history_notes.first_together(db, ids[2:], {ME}, accounts), ids[2:])
            history_notes.mark_read(db, ids[:1], {'cursor': None, 'items': [], 'dropped': {}, 'turns': 1, 'read': 1})
            self.assertEqual(history_notes.first_together(db, ids, {ME}, accounts), ids[:1])  # a later pass: always alone

    def test_one_mailbox_a_pass_and_only_that_one_is_marked_read(self):
        config = {**CONFIG, 'accounts': CONFIG['accounts'] + [{'id': 'home', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal'}]}
        app = object.__new__(a.App)
        app.store, app.config = self.store, config
        app.background_pause = lambda job=None, **k: None
        app.background_spaced = lambda: True
        app.background_started = lambda: None
        app.owner_emails = lambda: {ME}
        app.history_notes_model = self.model([])
        self.mail(50, 'I only send contracts as PDF, never as Word files.')
        self.store.commit_page('home', {}, [{'account_id': 'home', 'source_id': 'h1', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(days=9)).isoformat(),
                                             'title': 'Saturday', 'body': 'We keep Saturdays for the kids, no plans before noon.',
                                             'metadata': {'to': 'kim@else.example', 'labels': ['SENT']}, 'deleted': False}], history=True)
        self.in_()
        with self.store.connect() as db:
            history_store.save(db, 'home', {}, NOW.isoformat(), 10, NOW.isoformat(), True, 365)
            db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES('first_import:home',?)", (NOW.isoformat(),))
            db.execute("INSERT INTO milestones(name,at) VALUES('first_card_shown',?)", (NOW.isoformat(),))
            self.assertEqual(len(history_notes.due(db, config['accounts'], config)), 2)
        with patch.object(history_notes, 'FIRST_TOGETHER', 0):  # too many to read together (first_together)
            self.assertTrue(app.history_notes_step({}))
        app.history_notes_thread.join(10)
        with self.store.connect() as db:
            self.assertEqual(len(history_notes.due(db, config['accounts'], config)), 1)  # the other one still has its own pass to come
        self.assertTrue(app.history_notes_step({}))
        app.history_notes_thread.join(10)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, config['accounts'], config), [])

    def app(self):
        app = object.__new__(a.App)
        app.store, app.config = self.store, CONFIG
        app.owner_emails = lambda: {ME}
        app.background_pause = lambda job=None, **k: None
        self.mail(50, 'I only send contracts as PDF, never as Word files.')
        self.in_()
        return app

    def test_the_model_call_still_knows_where_the_messages_begin(self):
        app = self.app()
        with patch.object(history_notes_app.model_service, 'run', side_effect=lambda config, prompt, *_, **k: self.model([])(prompt)) as run:
            app.history_notes_run(['work'], {'model': lambda config: None})
        prompt = run.call_args_list[0].args[1]
        self.assertTrue(prompt[prompt.fixed:].startswith('H'))

    def test_the_review_turn_takes_the_nearest_level_the_model_has(self):
        # Included AI's models list only off: a medium review turn was refused, so the pass never finished
        app = self.app()
        app.chat_models = lambda read=True, owner=False: [{'ref': 'included/gpt-6-luna', 'levels': ['off', 'ultra']}]
        reply = self.model([{'kind': 'preference', 'text': 'You send contracts as PDF only.', 'quote': 'I only send contracts as PDF'}])
        sent, works = [], []

        def run(config, prompt, model=None, thinking=None, timeout=None, purpose=None, work=None):
            sent.append((model, thinking))
            works.append(work)
            return reply(prompt)
        with patch.object(history_notes_app.model_service, 'run', run):
            found = app.history_notes_run(['work'], {'model': lambda config: ('included', 'gpt-6-luna')})
        self.assertEqual(sent, [('included/gpt-6-luna', None), ('included/gpt-6-luna', 'off'), ('included/gpt-6-luna', 'off')])
        self.assertEqual(works, ['learning', 'learning_check', 'learning'])  # what Included AI hears each turn is for
        self.assertEqual(len(found['items']), 1)
        # on the main model (no background model): its own levels, never a chat default's; unknown ones: no level
        app.chat_models = lambda read=True, owner=False: [{'ref': 'included/gpt-6-luna', 'levels': ['off']},
                                                          {'ref': 'openai/gpt-6.2-sol', 'levels': ['low', 'medium', 'high']}]
        app.config = {**CONFIG, 'chat_model': {'model': 'openai/gpt-6.2-sol'}}
        for listed, level in ((app.chat_models, 'off'), (lambda read=True, owner=False: None, None)):
            app.chat_models, sent[:] = listed, []
            with self.store.connect() as db:  # a first pass again, not a later one with nothing new
                db.execute("DELETE FROM learning_state WHERE key LIKE 'history_notes%'")
                db.execute("DELETE FROM facts")
            with patch.object(history_notes_app.model_service, 'run', run), \
                    patch.object(history_notes_app, 'openclaw_model', return_value='included/gpt-6-luna'):
                app.history_notes_run(['work'], {'model': lambda config: None})
            self.assertEqual(sent[-1], (None, level))

    def test_a_turn_refused_after_others_answered_counts_as_a_try(self):
        app = self.app()
        answer = self.model([{'kind': 'preference', 'text': 'You send contracts as PDF only.', 'quote': 'I only send contracts as PDF'}])
        calls = []

        def refused_review(prompt, thinking=None):
            calls.append(prompt)
            if thinking:
                raise help_chat.Unavailable('refused')
            return answer(prompt)
        for n in range(1, history_notes_app.TRIES + 1):
            self.assertEqual(app.history_notes_run(['work'], ask=refused_review), {'error': 'Unavailable'})
            with self.store.connect() as db:
                self.assertEqual(history_notes.due(db, CONFIG['accounts'], CONFIG), [] if n == history_notes_app.TRIES else ['work'])
        self.assertEqual(len(calls), 2 * history_notes_app.TRIES)  # bounded: the turns of TRIES passes, then left alone

    def test_a_model_that_is_not_there_is_no_try(self):
        app = self.app()

        def away(prompt, thinking=None):
            raise help_chat.Unavailable('down')
        for _ in range(history_notes_app.TRIES + 1):
            app.history_notes_run(['work'], ask=away)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, CONFIG['accounts'], CONFIG), ['work'])  # nothing was spent: tried again later

    def test_a_first_turn_that_runs_out_of_time_is_a_try(self):
        app = self.app()

        def slow(prompt, thinking=None):
            raise help_chat.too_long()
        for _ in range(history_notes_app.TRIES):
            app.history_notes_run(['work'], ask=slow)
        with self.store.connect() as db:
            self.assertEqual(history_notes.due(db, CONFIG['accounts'], CONFIG), [])

    def test_step_runs_once_in_the_background_after_the_first_look(self):
        app = object.__new__(a.App)
        app.store, app.config = self.store, CONFIG
        app.background_pause = lambda job=None, **k: None
        app.background_spaced = lambda: True
        app.background_started = lambda: None
        app.owner_emails = lambda: {ME}
        app.history_notes_model = self.model([{'kind': 'preference', 'text': 'You send contracts as PDF only.', 'quote': 'I only send contracts as PDF'}])
        self.mail(50, 'I only send contracts as PDF, never as Word files.')
        self.in_()
        self.assertFalse(app.history_notes_step({}))  # before the first look did its job: never
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_card_shown',?)", (NOW.isoformat(),))
        self.assertTrue(app.history_notes_step({}))
        app.history_notes_thread.join(10)
        self.assertEqual([f['text'] for f in self.facts()], ['You send contracts as PDF only.'])
        self.assertFalse(app.history_notes_step({}))  # once per mailbox


if __name__ == '__main__':
    unittest.main()
