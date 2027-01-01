"""Work that only shows across separate threads (machine/routines/opportunities.py): off unless turned on; a ledger of a few checked facts
per thread, read again only when the thread changes; candidate groups found in code; two judging turns per area, never
across, and only what both propose; code checks every quote, date, organization, to-do and earlier join; a quiet
Machine keeps only clear, Graph-tied work; value first, at most CAP a week. Made-up data, a stand-in model."""
import datetime as dt
import json
import re
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.graph import core as graph
import machine.main as machine_main
from machine.routines import opportunities, what_changed
import timeutil

NOW = dt.datetime(2026, 11, 9, 18, tzinfo=dt.timezone.utc)
ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Larkspur', 'email': 'robin@larkspur.example'},
            {'id': 'p', 'service': 'gmail', 'boundary': 'personal:home', 'email': 'robin@mail.example'}]
NOISE = ('alpine banjo cactus dolphin ember falcon glacier harbor igloo jasmine kettle lantern meadow nectar orchid pepper '
         'quartz raven saffron tundra umbrella velvet walnut yonder').split()


class Opportunities(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        timeutil.pin(NOW)
        self.addCleanup(timeutil.pin, None)
        self.store = machine_main.Store(Path(self.temp.name) / 'o.sqlite')
        self.store.accounts = ACCOUNTS
        self.addCleanup(setattr, machine_main.Store, 'accounts', [])
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.fleet = self.store, {'accounts': ACCOUNTS}, None
        self.n, self.prompts, self.facts, self.judged = 0, [], {}, []
        self.verdict = lambda events, sample: None  # {event ids of the group's threads} -> one group's answer, or None
        self.app.opportunity_model = self.model
        quiet = mock.patch.object(opportunities, 'QUIET_LINKED', 0)  # small corpora are quiet; the quiet gate has its own test
        quiet.start()
        self.addCleanup(quiet.stop)
        for account in ('w', 'p'):  # other mail, so word scores work as in a real inbox
            for i in range(8):
                e = self.mail(account, f'other{i}', f'Sender {i} <s{i}@other{i}.example>', f'Note {i}', f'About {NOISE[i]} and {NOISE[i + 8]}.', days=10 + i)
                self.fact(e, f'{NOISE[i]} {NOISE[i + 8]} {NOISE[i + 16]}', f'About {NOISE[i]} and {NOISE[i + 8]}')

    def model(self, config, text):
        self.prompts.append(text)
        blocks = {int(n): [int(e) for e in re.findall(r'^  E(\d+) \|', body, re.M)]
                  for n, body in re.findall(r'^T(\d+)\b[^\n]*\n((?:  .*\n?)+)', text, re.M)}
        if text.startswith('Background task'):  # the ledger turn
            return json.dumps({f'T{n}': [f for e in ids for f in self.facts.get(e, [])] for n, ids in blocks.items()})
        sample = sum(1 for p in self.prompts if p.startswith('Weekly') and p.split('\n', 1)[0] == text.split('\n', 1)[0]) - 1
        out = {}
        for g, members in re.findall(r'^G(\d+): threads (.+)$', text, re.M):
            events = {e for t in re.findall(r'T(\d+)', members) for e in blocks[int(t)]}
            self.judged.append(events)
            out[f'G{g}'] = self.verdict(events, sample % 2) or {'propose': False}
        return json.dumps(out)

    def mail(self, account, thread, sender, subject, body, bulk=False, days=3, history=False, sent=False):
        self.n += 1
        meta = {'from': sender, 'to': ACCOUNTS[0 if account == 'w' else 1]['email'], 'thread_id': thread, 'labels': ['INBOX']}
        if sent:
            meta.update(labels=['SENT'], to=sender, **{'from': meta['to']})
        if bulk:
            meta['list_unsubscribe'] = '<mailto:u@list.example>'
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f's{self.n}', 'kind': 'gmail.message', 'deleted': False,
                                              'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(), 'title': subject, 'body': body, 'metadata': meta}], history=history)
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f's{self.n}',)).fetchone()[0]

    def fact(self, event, about, quote, kind='need', date=''):
        self.facts.setdefault(event, []).append({'kind': kind, 'about': about, 'date': date, 'source': f'E{event}', 'quote': quote})

    def run_once(self, current=NOW):
        timeutil.pin(current)
        with self.store.connect() as db:
            run_id = opportunities.begin(db)
        made = self.app.opportunity_run(run_id, current)
        with self.store.connect() as db:
            cards = [dict(r) for r in db.execute("SELECT title,body,event_ids FROM suggestions WHERE dedupe_key LIKE 'opportunity:%'")]
            db.execute('DELETE FROM opportunity_runs')
            db.commit()
        return made, cards

    def revisit(self, dry=False, current=NOW):
        with self.store.connect() as db:
            run_id = opportunities.begin(db)
        titles, error = self.app.opportunity_pass(run_id, current, dry=dry, revisit=True)
        self.assertIsNone(error)
        return titles

    def planted(self, area, thread, past, fresh, change='launch', old_from='past@vendor.example', new_from='new@team.example'):
        """An older message and a new one on the same matter, and the answer both judges give when they see the pair."""
        old = self.mail(area, thread, old_from, 'Earlier', past, days=180, history=True, sent=change == 'decision')
        new = self.mail(area, thread + '-now', new_from, 'News', fresh)
        title = f'Follow up on {thread} now'
        return frozenset([old, new]), dict(propose=True, value=3, change=change, title=title, why=past + ' ' + fresh,
                                           work='Hello, here is the update you asked about.', quotes=[dict(source=f'E{old}', quote=past), dict(source=f'E{new}', quote=fresh)])

    def ready(self):
        with self.store.connect() as db:
            db.executemany('INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)', [('first_import:' + i, NOW.isoformat()) for i in ('w', 'p')])

    def test_revisit_keeps_a_decision_told_to_the_person_who_now_reports_the_change(self):
        # Not a check-in: the owner's own choice, and the colleague it was told to says its premise broke.
        pair, answer = self.planted('w', 'freight', 'We chose rail over air because freight volumes stayed low.',
                                    'Freight volumes have tripled beyond rail capacity.', 'decision', 'Sam Lee <sam@ops.example>', 'Sam Lee <sam@ops.example>')
        self.verdict = lambda ids, _: answer if frozenset(ids) == pair else None
        self.ready()
        self.assertEqual([answer['title']], self.revisit())

    def chat(self, account, chat, sender, body, days, history=False):
        self.n += 1
        meta = {'chat_id': chat, 'chat_name': sender, 'from': sender, 'sender_display': sender, 'from_me': False,
                'message_id': f'm{self.n}', 'display_text': False}
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f's{self.n}', 'kind': 'whatsapp.message', 'deleted': False,
                                              'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(), 'title': sender, 'body': body, 'metadata': meta}], history=history)
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f's{self.n}',)).fetchone()[0]

    def test_revisit_reads_every_channel_but_never_across_work_and_personal(self):
        # A WhatsApp recommendation meets an email need on the same side, also in a mailbox from before connections
        # named their service; the same words in a Work chat are never put next to it.
        accounts = [dict(ACCOUNTS[0]), {k: v for k, v in ACCOUNTS[1].items() if k != 'service'},
                    {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal:home'}, {'id': 'wb', 'service': 'whatsapp', 'boundary': 'work:Larkspur'}]
        self.store.accounts = self.app.config['accounts'] = accounts
        past = 'If you ever need a piano tuner, Joost Smit tuned ours and was very precise.'
        fresh = 'The piano at home is out of tune, please have it tuned by a piano tuner before the exam.'
        old = self.chat('wa', 'anke@s.whatsapp.net', 'Anke Vos', past, days=150, history=True)
        work = self.chat('wb', 'kai@s.whatsapp.net', 'Kai Berg', 'Our office piano tuner was very precise, ask me for his number.', days=160, history=True)
        new = self.mail('p', 'piano', 'Riverside School <office@school.example>', 'Piano exam', fresh)
        answer = dict(propose=True, value=3, change='need', title='Ask Joost Smit to tune the piano before the exam', why=past + ' ' + fresh,
                      work='Hi Joost, could you tune our piano before the exam?', quotes=[dict(source=f'E{old}', quote=past), dict(source=f'E{new}', quote=fresh)])
        self.verdict = lambda ids, _: answer if frozenset(ids) == {old, new} else None
        self.ready()
        with self.store.connect() as db:
            db.executemany('INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)', [('first_import:' + i, NOW.isoformat()) for i in ('wa', 'wb')])
        self.assertEqual([answer['title']], self.revisit())
        self.assertIn({old, new}, self.judged)
        self.assertFalse(any(work in ids for ids in self.judged))
        prompt = next(p for p in self.prompts if f'E{old} |' in p)
        self.assertIn('| WhatsApp message | with Anke Vos', prompt)
        self.assertIn('| email | with Riverside School <office@school.example>', prompt)
        self.assertNotIn('s.whatsapp.net', prompt)

    def test_revisit_never_judges_a_programs_mail_or_the_owners_own_template(self):
        # A no-reply notice and the owner sending the same pitch again share every word, yet nobody said anything new.
        notice, _ = self.planted('w', 'invoice', 'Your invoice for the regional audit plan is ready.',
                                 'Your invoice for the regional audit plan is ready to download now.',
                                 old_from='Billing <no-reply@vendor.example>', new_from='Billing <no-reply@vendor.example>')
        old = self.mail('w', 'pitch-1', 'Ann Diaz <ann@prospect.example>', 'Intro', 'I look forward to talking about the regional audit plan.',
                        days=180, history=True, sent=True)
        new = self.mail('w', 'pitch-2', 'Bo Chen <bo@lead.example>', 'Intro', 'I look forward to talking about the regional audit plan soon.', sent=True)
        self.verdict = lambda ids, _: None
        self.ready()
        self.assertEqual([], self.revisit())
        self.assertFalse(any(notice & set(ids) or {old, new} <= set(ids) for ids in self.judged))

    def test_revisit_over_the_weekly_cap_comes_next_week(self):
        found = dict(self.planted('w', f'feature{n}', f'We cannot buy without {w} reports.', f'The {w} reports shipped today.')
                     for n, w in enumerate(('regional', 'quarterly', 'carbon', 'payroll', 'inventory')))
        self.verdict = lambda ids, _: found.get(frozenset(ids))
        self.ready()
        first = self.revisit()
        self.assertEqual(opportunities.CAP, len(first))
        self.assertEqual(len(found) - opportunities.CAP, len(self.revisit(current=NOW + dt.timedelta(days=7))))

    def test_revisit_judges_rare_shared_words_first_and_every_message_once_before_twice(self):
        def said(body, who='a', sent=False):
            return {'people': {who: ''}, 'events': [{'title': '', 'body': body, 'sent': sent}]}
        usual = 'invoice delivery planning'
        found = {'long': said(usual + ' budget', 'x'), **{f'old{n}': said(usual, f'o{n}') for n in range(4)},
                 'tuner': said('harpsichord restorer', 'b'), 'school': said('harpsichord restorer concert', 'c'),
                 'before': said('lighthouse novel', 'd'), 'again': said('lighthouse novel hello', 'd')}
        order = what_changed.ordered(found, [('before', 'again'), *((f'old{n}', 'long') for n in range(4)), ('tuner', 'school'), ('tuner', 'school')])
        # two rare words before three everyday ones, then the long mail's other pairs, and the same sender again last
        self.assertEqual([['tuner', 'school'], ['old0', 'long'], ['old1', 'long'], ['old2', 'long'], ['old3', 'long'], ['before', 'again']], order)

    def test_revisit_asks_once_more_about_the_pair_the_judges_disagree_on(self):
        pair, answer = self.planted('w', 'exports', 'We cannot buy without regional exports.', 'The regional exports shipped today.')
        self.ready()
        for yes, titles in ((1, []), (0, [answer['title']])):  # the third look answers as the first one did
            with self.store.connect() as db:
                db.execute('DELETE FROM opportunity_asked') if yes == 0 else None
            self.prompts.clear()
            self.verdict = lambda ids, sample: answer if frozenset(ids) == pair and sample == yes else None
            self.assertEqual(titles, self.revisit())
            self.assertEqual(['G1'], re.findall(r'^(G\d+): threads', self.prompts[2], re.M))

    def test_revisit_keeps_at_most_two_useful_ones_a_week(self):
        found = dict(self.planted('w', f'feature{n}', f'We cannot buy without {w} reports.', f'The {w} reports shipped today.')
                     for n, w in enumerate(('regional', 'quarterly', 'carbon')))
        self.verdict = lambda ids, sample: found.get(frozenset(ids)) and dict(found[frozenset(ids)], value=3 - sample)  # 3, then 2
        self.ready()
        self.assertEqual(opportunities.LOW, len(self.revisit()))

    def test_revisit_offline_comparison(self):
        # Replay fixed judgments only when both sources actually reached the judges.
        cases = [
            ('w', 'launch', 'We cannot buy without regional audit exports.', 'Regional audit exports shipped this morning.',
             'Offer the regional audit exports trial', 'Would you like to try the regional audit exports you needed?'),
            ('p', 'need', 'For slate roofing I recommend Cedar Repairs.', 'We need slate roofing repairs before winter.',
             'Ask Cedar Repairs for an estimate', 'Could you quote our slate roofing repairs before winter?'),
            ('w', 'decision', 'We chose rail over air because freight volumes stayed low.', 'Freight volumes have tripled beyond rail capacity.',
             'Reconsider the rail freight contract', 'Rail no longer covers volume. Compare air overflow with extra rail capacity.'),
        ]
        expected = {}
        for area, change, past, fresh, title, work in cases:
            old = self.mail(area, change, 'past@vendor.example', 'Earlier', past, days=180, history=True, sent=change == 'decision')
            new = self.mail(area, change + '-now', 'new@team.example', 'News', fresh)
            expected[frozenset([old, new])] = dict(propose=True, value=3, change=change, title=title, why=past + ' ' + fresh, work=work,
                quotes=[dict(source=f'E{old}', quote=past), dict(source=f'E{new}', quote=fresh)])
        for n, (area, past, fresh) in enumerate([
                ('w', 'Please send the copper samples.', 'Copper samples were delivered.'),
                ('w', 'We need orbital charts.', 'Orbital charts might launch next year.'),
                ('p', 'My favorite hiking trail.', 'Remember that hiking trail last year?'),
                ('w', 'Try bay window installers.', 'Need bay window installers.'),
                ('p', 'Talk to our garden designer.', 'We need a garden designer.'),
                ('w', 'A storage upgrade blocks buying.', 'The storage upgrade shipped.')]):
            self.mail(area, f'prior{n}', 'contact@old.example', 'Past', past, history=True, days=200)
            self.mail('w' if n == 4 else area, f'after{n}', 'other@new.example', 'Recent', fresh, history=n == 3, bulk=n == 5)
        repeated = 'We still need a dedicated billing portal.'
        self.mail('w', 'billing-before', 'contact@old.example', 'Billing', repeated, history=True, days=150)
        self.mail('w', 'billing-again', 'other@new.example', 'Update', repeated)
        self.verdict = lambda ids, _: expected.get(frozenset(ids))
        self.assertEqual([], self.run_once()[1])
        self.prompts.clear()
        with self.store.connect() as db:
            db.execute("DELETE FROM milestones WHERE name LIKE 'first_import:%'")
            db.executemany("INSERT OR IGNORE INTO milestones(name,at) VALUES(?,?)", [('first_page:' + i, NOW.isoformat()) for i in ('w', 'p')])
        self.assertEqual([], self.revisit())  # still importing
        self.assertFalse(self.prompts)
        with self.store.connect() as db:
            db.executemany('INSERT INTO milestones(name,at) VALUES(?,?)', [('first_import:' + i, NOW.isoformat()) for i in ('w', 'p')])
        titles = sorted(c[4] for c in cases)
        self.assertEqual(titles, sorted(self.revisit(dry=True)))
        self.assertEqual(titles, sorted(self.revisit()))
        self.assertEqual(8, len(self.prompts))
        self.assertFalse(any('garden designer' in s or 'bay window' in s or 'storage upgrade' in s or repeated in s for s in self.prompts))
        self.prompts.clear()
        self.assertEqual([], self.revisit())
        self.assertFalse(self.prompts)
        with self.store.connect() as db:
            rows = db.execute("SELECT title,body,event_ids FROM suggestions").fetchall()
            self.assertEqual({p['title']: p['work'] for p in expected.values()}, {r['title']: r['body'].split('\n\n')[-1] for r in rows})
            self.assertEqual(set(expected), {frozenset(json.loads(r['event_ids'])) for r in rows})
            db.execute("UPDATE suggestions SET status='rejected'")
            db.execute("UPDATE opportunity_items SET created_at='2020-01-01'")
        self.mail('w', 'release-2', 'new@team.example', 'Launch', 'Regional audit exports are now available.')
        self.assertEqual([], self.revisit())
        self.assertFalse(self.prompts)

    def boxes(self, second='Ben Cole <ben@birch.example>', days=3):
        a = self.mail('w', 'a', 'Ana Ruiz <ana@quarry.example>', 'Carton price', 'From 1 January our mailer boxes cost 12% more.', days=days)
        b = self.mail('w', 'b', second, 'Quote', 'We can supply mailer boxes at 0.41 each.', days=days)
        self.fact(a, 'mailer boxes cardboard cartons price increase', 'our mailer boxes cost 12% more', 'price')
        self.fact(b, 'mailer boxes cardboard cartons supply quote', 'We can supply mailer boxes at 0.41', 'offer')
        return a, b

    def proposal(self, a, b, title='Compare the mailer box quotes before January', work='Ben quoted 0.41 a box.', value=3,
                 why='Quarry raises prices from 1 January and Birch quoted less.'):
        return {'propose': True, 'value': value, 'title': title, 'why': why, 'work': work,
                'quotes': [{'source': f'E{a}', 'quote': 'our mailer boxes cost 12% more'}, {'source': f'E{b}', 'quote': 'mailer boxes at 0.41'}]}

    def test_an_areas_open_promises_are_placed_by_the_reviews_word(self):
        """The judging turn's open promises: in the area the review placed them, else their mailbox's
        (row_sides.promise_side)."""
        with self.store.connect() as db:
            add = ("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at,area) "
                   "VALUES('mine','Sam',?,?,1,?,'open',?,?,?)")
            at = timeutil.now()
            for what, account, area in (('Send the quote', 'w', None), ('Bring the cake', 'w', 'personal'), ('Send the invoice', 'p', 'work:Larkspur')):
                db.execute(add, (what, at, account, at, at, area))
            work = [p['what'] for p in opportunities.context(db, ACCOUNTS, 'work', timeutil.clock())[1]]
            home = [p['what'] for p in opportunities.context(db, ACCOUNTS, 'personal', timeutil.clock())[1]]
        self.assertCountEqual(work, ['Send the quote', 'Send the invoice'])
        self.assertEqual(home, ['Bring the cake'])

    def test_a_promise_on_an_account_with_no_scope_is_personal_as_its_to_dos_are(self):
        """An account with no scope and no Work boundary labels its to-dos Personal (suggestion_scope): its promises
        with no word from the review are in the Personal judging turn too."""
        accounts = [*ACCOUNTS, {'id': 'x', 'service': 'whatsapp'}]
        with self.store.connect() as db:
            at = timeutil.now()
            db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) "
                       "VALUES('mine','Kim','Return the ladder',?,1,'x','open',?,?)", (at, at, at))
            home = [p['what'] for p in opportunities.context(db, accounts, 'personal', timeutil.clock())[1]]
            work = [p['what'] for p in opportunities.context(db, accounts, 'work', timeutil.clock())[1]]
        self.assertEqual(home, ['Return the ladder'])
        self.assertEqual(work, [])

    def test_goals_order_proposals_in_code_and_never_reach_a_prompt_or_a_draft(self):
        """With goals on, a Personal goal and a Work one: no judging prompt, to-do title or draft carries their words."""
        from machine.routines import goals
        self.app.config['goals'] = True
        with self.store.connect() as db:
            goals.change(db, 'add', {'text': 'Get pregnant before the summer', 'area': 'personal'})
            goals.change(db, 'add', {'text': 'Cut our mailer boxes spend by a third', 'area': 'work'})
        a, b = self.boxes()
        p = self.proposal(a, b)
        self.verdict = lambda events, sample: p if {a, b} <= events else None
        made, cards = self.run_once()
        self.assertEqual(1, made)
        said = '\n'.join(self.prompts) + json.dumps(cards)
        for words in ('pregnant', 'by a third', 'Goals the owner'):
            self.assertNotIn(words, said)

    def test_off_by_default(self):
        self.app.config['review_worker'] = {'enabled': True}
        self.assertIsNone(self.app.opportunity_step())
        self.assertFalse(opportunities.on({}))
        self.assertTrue(opportunities.on({'opportunities': True}))

    def test_failed_goal_ranking_leaves_connect_the_dots_working(self):
        a, b = self.boxes()
        proposal = self.proposal(a, b)
        self.verdict = lambda events, sample: proposal if {a, b} <= events else None
        with mock.patch('machine.routines.goals.confirmed', side_effect=sqlite3.OperationalError), self.assertLogs('personal-assistant', 'WARNING') as log:
            made, cards = self.run_once()
        self.assertEqual(made, 1)
        self.assertEqual(cards[0]['title'], proposal['title'])
        self.assertIn('goals opportunity error=OperationalError', '\n'.join(log.output))

    def test_two_threads_about_one_thing_make_a_to_do_without_made_up_dates(self):
        a, b = self.boxes()
        p = self.proposal(a, b, work='Ben quoted 0.41 a box. Order before December 15 to save.')
        self.verdict = lambda events, sample: p if {a, b} <= events else None
        made, cards = self.run_once()
        self.assertEqual(1, made)
        self.assertIn('1 January', cards[0]['body'])
        self.assertNotIn('December 15', cards[0]['body'])  # a date the messages don't give is taken out
        self.assertEqual(sorted([a, b]), sorted(json.loads(cards[0]['event_ids'])))
        self.assertEqual(0, self.run_once()[0])  # the same threads are never joined twice

    def test_the_ledger_reads_a_thread_again_only_when_it_changes(self):
        a, b = self.boxes()
        self.run_once()
        self.assertEqual(1, sum('Carton price' in p for p in self.prompts if p.startswith('Background task')))
        self.prompts.clear()
        self.run_once(NOW + dt.timedelta(days=7))
        self.assertFalse(any(p.startswith('Background task') for p in self.prompts))  # nothing new: nothing read
        self.assertFalse(any(p.startswith('Weekly') for p in self.prompts))  # and the group judged before is not asked again
        self.mail('w', 'b', 'Ben Cole <ben@birch.example>', 'Re: Quote', 'The 0.41 holds until spring.', days=-6)
        self.prompts.clear()
        self.run_once(NOW + dt.timedelta(days=7))
        ledger = [p for p in self.prompts if p.startswith('Background task')]
        self.assertEqual(1, len(ledger))
        self.assertIn('Re: Quote', ledger[0])
        self.assertNotIn('Carton price', ledger[0])

    def test_a_fact_needs_its_quote_and_a_date_its_day(self):
        a, b = self.boxes()
        self.facts[a].append({'kind': 'date', 'about': 'price change day', 'date': '2027-01-02', 'source': f'E{a}', 'quote': 'From 1 January'})
        self.facts[b].append({'kind': 'need', 'about': 'mailer boxes cartons', 'date': '', 'source': f'E{b}', 'quote': 'words nobody wrote'})
        self.run_once()
        with self.store.connect() as db:
            kept = {r['thread']: json.loads(r['facts']) for r in db.execute('SELECT thread,facts FROM opportunity_facts')}
        self.assertEqual(['price'], [f['kind'] for f in kept['w|a']])  # 2 January is not the day the message gives
        self.assertEqual(['offer'], [f['kind'] for f in kept['w|b']])

    def test_one_shared_word_or_one_person_makes_no_candidate(self):
        a = self.mail('w', 'a', 'Emma Clarke <emma@clarke.example>', 'Seafoam order', 'Two skeins of Seafoam please.')
        b = self.mail('w', 'b', 'Emma Dyer <emma.dyer@dyer.example>', 'Restock?', 'Will the shop be open on Monday?')
        self.fact(a, 'yarn skeins wool order', 'Two skeins of Seafoam', 'need')
        self.fact(b, 'shop opening hours order', 'Will the shop be open', 'need')
        c = self.mail('w', 'c', 'Ana Ruiz <ana@quarry.example>', 'Carton price', 'Our mailer boxes cost 12% more.')
        d = self.mail('w', 'd', 'Ana Ruiz <ana@quarry.example>', 'Cartons', 'Mailer boxes are back in stock.')
        self.fact(c, 'mailer boxes cardboard cartons price increase', 'Our mailer boxes cost 12% more', 'price')
        self.fact(d, 'mailer boxes cardboard cartons stock', 'Mailer boxes are back in stock', 'offer')
        self.run_once()
        self.assertEqual([], self.judged)
        self.assertFalse(any(p.startswith('Weekly') for p in self.prompts))

    def test_one_judging_pair_per_area_never_across_and_bulk_stays_out(self):
        self.boxes()
        self.mail('w', 'n', 'news@weekly.example', 'Tips', 'Weekly tips about mailer boxes', bulk=True)
        c = self.mail('p', 'c', 'Mia <mia@mail.example>', 'Dinner', 'Dinner on Friday 13 November at our place?')
        d = self.mail('p', 'd', 'Tom <tom@mail.example>', 'Visit', 'We land on Friday 13 November in the evening.')
        self.fact(c, 'dinner invitation evening', 'Dinner on Friday 13 November', 'date', '2026-11-13')
        self.fact(d, 'family visit arrival evening', 'We land on Friday 13 November', 'date', '2026-11-13')
        self.run_once()
        judging = [p for p in self.prompts if p.startswith('Weekly')]
        self.assertEqual(4, len(judging))  # two samples per area
        work = [p for p in judging if 'work mail' in p]
        self.assertEqual(2, len(work))
        self.assertTrue(all('Dinner on Friday' not in p and 'Weekly tips' not in p for p in work))
        self.assertTrue(all('mailer boxes' not in p for p in judging if 'personal mail' in p))

    def test_only_what_both_samples_propose_is_kept(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b) if sample == 0 else None
        self.assertEqual(0, self.run_once()[0])
        with self.store.connect() as db:
            db.execute('DELETE FROM opportunity_asked')
            db.commit()
        self.verdict = lambda events, sample: self.proposal(a, b, value=2 if sample else 3)
        self.assertEqual(1, self.run_once()[0])

    def test_value_one_is_no_proposal(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b, value=1)
        self.assertEqual(0, self.run_once()[0])

    def test_a_date_already_over_or_a_title_with_a_made_up_date_is_dropped(self):
        a = self.mail('w', 'a', 'Leon Hart <leon@brightline.example>', 'Tickets', 'Free tickets for the boat show on October 24, stand 112.', days=20)
        b = self.mail('w', 'b', 'Victor Lamb <victor@lamb.example>', 'Show?', 'Are you going to the boat show on the 24th? Engines to see.', days=18)
        self.fact(a, 'boat show trade fair tickets', 'Free tickets for the boat show', 'offer')
        self.fact(b, 'boat show trade fair visit engines', 'going to the boat show', 'need')
        shown = {'propose': True, 'value': 3, 'title': 'Offer Victor a boat show ticket', 'why': 'Leon has tickets for October 24.',
                 'work': 'To Victor: shall we meet at stand 112 on October 24?',
                 'quotes': [{'source': f'E{a}', 'quote': 'Free tickets for the boat show'}, {'source': f'E{b}', 'quote': 'going to the boat show'}]}
        self.verdict = lambda events, sample: shown
        self.assertEqual(0, self.run_once()[0])  # October 24 is over on November 9
        self.assertTrue(opportunities.all_dates_over('the show on October 24', NOW))
        self.assertFalse(opportunities.all_dates_over('the show on October 24, the next on November 20', NOW))
        self.assertFalse(opportunities.all_dates_over('no date at all', NOW))
        self.assertFalse(opportunities.all_dates_over('ask them before Friday', NOW))
        self.assertTrue(opportunities.all_dates_over('the show on Saturday October 24', NOW))
        a2, b2 = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a2, b2, title='Switch mailer boxes to Birch by December 1') if a2 in events else None
        self.assertEqual(0, self.run_once()[0])

    def test_not_needed_on_every_threads_to_do_drops_it(self):
        a, b = self.boxes()
        for n, event in enumerate((a, b)):
            card = self.store.suggest(f'test:{n}', f'Reply about the boxes {n}', 'Reply.', [event])
            self.store.decide(card['id'], 'reject', '', f'd-{n}', 'dashboard')
        self.verdict = lambda events, sample: self.proposal(a, b)
        self.assertEqual(0, self.run_once()[0])

    def test_several_organizations_get_one_message_each(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b, work='Hi Ana and Ben, we pick one supplier for the boxes.')
        self.assertEqual(0, self.run_once()[0])
        people = {'mara@fernhill.example': 'Mara Lind', 'liesel@penrose.example': 'Liesel Penn'}
        self.assertTrue(opportunities.group_mail('Hi Mara and Liesel, we run one session.', people))
        self.assertTrue(opportunities.group_mail('Send it with Liesel in cc.', people))
        self.assertFalse(opportunities.group_mail('Write to each separately. Hi Mara, we run a session.', people))
        self.assertFalse(opportunities.group_mail('Hi Mara and Liesel', {'mara@fernhill.example': 'Mara Lind', 'liesel@fernhill.example': 'Liesel Penn'}))

    def test_a_title_says_one_message_each(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b, title='Ask Quarry and Birch for box prices together')
        self.assertEqual(0, self.run_once()[0])
        self.assertIn('never "together"', next(p for p in self.prompts if p.startswith('Weekly')))

    def test_one_person_on_two_addresses_is_one_once_the_graph_joined_them(self):
        a, b = self.boxes('Ana Ruiz <ana.ruiz@birch.example>')
        with self.store.connect() as db:
            graph.merge(db, 'email:ana@quarry.example', 'email:ana.ruiz@birch.example', True, NOW.isoformat(), source='owner')
            db.commit()
            graph.build(db, self.app.config, NOW.isoformat())
            db.commit()
        self.verdict = lambda events, sample: self.proposal(a, b)
        self.assertEqual(0, self.run_once()[0])  # the "two offers" are one person's: no candidate at all
        self.assertEqual([], self.judged)

    def test_a_quiet_machine_keeps_only_clear_graph_tied_work(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b)
        with mock.patch.object(opportunities, 'QUIET_LINKED', 12):
            self.assertEqual(0, self.run_once()[0])  # value 3, but nothing the Graph ties: Quarry and Birch
        c = self.mail('w', 'c', 'Ana Ruiz <ana@quarry.example>', 'Export bug', 'The export drops the last row of the invoice report.')
        d = self.mail('w', 'd', 'Ben Cole <ben@quarry.example>', 'Rollout', 'Our second office needs the invoice report export next week.')
        self.fact(c, 'invoice report export missing rows bug', 'The export drops the last row', 'problem')
        self.fact(d, 'invoice report export rollout second office', 'needs the invoice report export', 'need')
        with self.store.connect() as db:
            graph.build(db, self.app.config, NOW.isoformat())
            db.commit()
        quotes = [{'source': f'E{c}', 'quote': 'The export drops the last row'}, {'source': f'E{d}', 'quote': 'needs the invoice report export'}]
        fix = {'propose': True, 'value': 2, 'title': 'Fix the invoice export before the second office starts', 'why': 'One company, one bug.',
               'work': 'Plan: fix the last-row bug, then roll out.', 'quotes': quotes}
        self.verdict = lambda events, sample: fix if c in events else None
        with mock.patch.object(opportunities, 'QUIET_LINKED', 12):
            self.assertEqual(0, self.run_once()[0])  # tied, but only useful: not on a quiet Machine
            with self.store.connect() as db:
                db.execute('DELETE FROM opportunity_asked')
                db.commit()
            fix['value'] = 3
            self.assertEqual(1, self.run_once()[0])  # clear work, and the same organization as the Graph resolved it

    def test_value_first_and_at_most_cap(self):
        made = [{'title': f't{n}', 'value': v, 'rank': n} for n, v in enumerate((2, 3, 2, 3, 3, 3, 2))]
        kept = opportunities.keep(made)
        self.assertEqual(['t1', 't3', 't4', 't5'], [p['title'] for p in kept])
        self.assertEqual(['t0', 't2'], [p['title'] for p in opportunities.keep([p for p in made if p['value'] == 2])])
        self.assertEqual(opportunities.CAP, len(kept))

    def test_dates(self):
        self.assertEqual({('md', 12, 4)}, opportunities.dates_in('Inspection on 4 December.'))
        self.assertEqual({('md', 12, 4)}, opportunities.dates_in('le 4 décembre'))
        self.assertEqual({('md', 11, 15)}, opportunities.dates_in('by November 15th'))
        self.assertIn(('md', 12, 10), opportunities.dates_in('closed Wednesday 9 to Friday 11 December'))  # a range holds each day
        self.assertIn(('md', 12, 10), opportunities.dates_in('vom 9. bis 11. Dezember'))
        self.assertEqual({('md', 12, 5)}, opportunities.dates_in('antes do dia 5 de dezembro'))
        self.assertEqual({('md', 1, 1)}, opportunities.dates_in('a partir de 1º de janeiro'))
        self.assertEqual({('md', 8, 18), ('wd', 4)}, opportunities.dates_in('18 de agosto, sexta-feira'))
        self.assertTrue(opportunities.past_timing('Send it by 30 outubro.', NOW))
        self.assertEqual('O Rui pediu menos.', opportunities.without_made_up_dates('O Rui pediu menos. Assinar até 15 de dezembro.', set()))
        self.assertEqual({('md', 5, 4)}, opportunities.dates_in('May 4'))  # one name in another language takes no other's
        self.assertEqual('Ben quoted less.', opportunities.without_made_up_dates('Ben quoted less. Sign by November 15.', set()))
        self.assertTrue(opportunities.past_timing('a shared session in the first week of November', NOW))
        self.assertTrue(opportunities.past_timing('Send it by 30 October.', NOW))
        self.assertFalse(opportunities.past_timing('the invoice of 3 November shows the old rate', NOW))  # when it happened, not when to act
        self.assertFalse(opportunities.past_timing('book it for Thursday 10 December', NOW))
        self.assertFalse(opportunities.past_timing('by the end of November', NOW))


if __name__ == '__main__':
    unittest.main()
