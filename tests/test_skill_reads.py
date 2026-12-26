"""One-call reads (machine/skills/reads.py): the reads a skill's runs made on PROMOTE to-dos that worked out, the same once each
to-do's own details are put back as inputs, are done by the Machine in one call for a later run of that skill. Each is
tested on the to-dos it came from first; it only reads, through the same events path and gates as the run's own call;
an input the to-do lacks, a failing read or the flag off leaves the run to read as usual; runs that read again anyway
or say the skill no longer works retire them. All local, made-up data; no model, nothing sent."""
import datetime as dt
import itertools
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine.learning import memory_use
from machine.skills import reads as sr
from machine.skills import core as skills
from machine import timeutil

ACCOUNTS = [{'id': 'w', 'boundary': 'work:acme.example', 'email': 'owner@acme.example'},
            {'id': 'p', 'boundary': 'personal', 'email': 'owner@home.example'}]
ORGS = ['Northwind', 'Contoso', 'Fabrikam', 'Tailspin', 'Litware', 'Proseware']
SKILL = ('Renew supplier contracts', 'Use for supplier renewal tasks: renew supplier contracts.',
         '## Steps\n1. Read the renewal notice and the current contract terms.\n2. Draft the renewal reply.')


class SkillReads(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.store.accounts = [dict(x) for x in ACCOUNTS]
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'timezone': 'Europe/Brussels', 'skill_reads': True,
                           'openclaw_state': self.temp.name + '/none.sqlite'}
        self.workspace = Path(self.temp.name) / 'workspace'
        self.app.skills = skills.Skills(self.store.connect, self.workspace)
        start, tick = dt.datetime.now(dt.timezone.utc).replace(microsecond=0), itertools.count()
        p_ = patch.object(timeutil, 'clock', lambda *a: start + dt.timedelta(seconds=next(tick))); p_.start(); self.addCleanup(p_.stop)
        self.n = itertools.count()
        self.skill = self.app.skills.learn(*SKILL)
        with self.store.connect() as db:
            self.slug = db.execute('SELECT slug FROM skills WHERE id=?', (self.skill,)).fetchone()[0]
        for org in ORGS:  # each supplier's contract terms, from long ago, and another supplier's noise
            self.message('w', f'{org} contract terms', f'The {org} contract renews yearly; notice period 60 days.', f'legal@{org.lower()}.example', '2026-06-01T09:00:00+00:00')

    # ---------------------------------------------------------------- made-up data
    def act(self, action, owner=False, **args):
        return self.app.action(action, args, owner_dashboard=owner)

    def message(self, account, title, body, sender, at='2026-11-03T09:00:00+00:00'):
        n = next(self.n)
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': at,
                                              'title': title, 'body': body, 'deleted': False,
                                              'metadata': {'from': sender, 'to': 'owner@acme.example', 'labels': ['INBOX'], 'thread_id': f't{n}'}}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f'm{n}',)).fetchone()[0]

    def todo(self, org, account='w'):
        sid = self.act('card_new', owner=True, text=f'Renew the {org} contract', scope='work' if account == 'w' else 'personal')['id']
        eid = self.message(account, f'{org} renewal notice', f'Your {org} subscription renews next month.', f'Billing <billing@{org.lower()}.example>')
        with self.store.connect() as db:
            node = f'org:{org.lower()}.example'
            db.execute('INSERT OR IGNORE INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                       (node, 'org', org, 1.0, timeutil.now(), 1, '{}'))
            db.execute('UPDATE suggestions SET event_ids=?,org=?,account_ids=? WHERE id=?', (json.dumps([eid]), node, json.dumps([account]), sid))
        return sid

    def doit(self, sid, job, *calls, opened=True):
        """A run of the to-do, recorded as the bridge records it: it opened the skill (its SKILL.md), then these
        assistant_signals calls ({action, args}), each through the real action so its reads are what a run reads."""
        stamp = timeutil.now()
        with self.store.connect() as db:
            db.execute('DELETE FROM preparations WHERE suggestion_id=?', (sid,))
            db.execute("UPDATE suggestions SET status='accepted' WHERE id=?", (sid,))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,?,?,'running',?,?)", (sid, 'd-' + job, job, stamp, stamp))
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,history_read,input_event_ids) VALUES(?,?,?,'running',?,1,'[]')",
                       (job, sid, job, stamp))
        out = []
        steps = ([('read', {'path': str(self.workspace / 'skills' / skills.FOLDER / self.slug / 'SKILL.md')})] if opened else []) + \
            [('assistant_signals', c) for c in calls]
        for n, (tool, params) in enumerate(steps):
            call = {'job_id': job, 'call_id': f'c{n}', 'tool': tool}
            self.assertTrue(self.act('preparation_tool_intent', **call, params=params)['active'])
            result = self.act(params['action'], **{**params.get('args', {}), '_prep_run': job}) if tool == 'assistant_signals' else {'content': 'text'}
            out.append(result)
            self.act('preparation_tool_result', **call, result=result)
        self.app.learned_used(sid, job)
        return out

    def done(self, sid):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed',outcome=? WHERE id=?", (json.dumps({'state': 'done'}), sid))

    @staticmethod
    def terms(org, account='w'):
        return {'action': 'events', 'args': {'account_ids': [account], 'query': f'{org} contract', 'kinds': ['gmail.message'], 'limit': 5}}

    def worked(self, orgs=ORGS[:3], extra=()):
        for org in orgs:
            sid = self.todo(org)
            self.doit(sid, 'job-' + org, self.terms(org), *extra)
            self.done(sid)

    def ready(self):
        return self.app.skill_reads_of(self.slug)

    # ---------------------------------------------------------------- tests
    def test_three_done_to_dos_with_the_same_read_make_it_one_call(self):
        self.worked(ORGS[:2])
        self.assertEqual(self.ready(), [])  # two are not enough
        self.assertEqual(self.app.skill_reads_lines(), '')
        self.worked(ORGS[2:3])
        reads = self.ready()
        self.assertEqual([r['read'] for r in reads], [{'account_ids': 'todo', 'query': '{org} contract', 'kinds': ['gmail.message'], 'semantic': False}])
        self.assertIn(f'- {self.slug}: Renew supplier contracts', self.app.skill_reads_lines())
        sid = self.todo('Tailspin')  # a held-out to-do of the same kind
        got = self.doit(sid, 'job-new', {'action': 'events', 'args': {'skill_reads': self.slug}})[-1]
        self.assertEqual([v['title'] for v in got['events']], ['Tailspin contract terms'])
        self.assertEqual(got['reads'][0]['read'], 'events query="{org} contract" kinds=gmail.message on the to-do\'s accounts')
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT how FROM memory_use WHERE kind='skill' AND run_id='job-new' AND how='ran'").fetchone()[0], 'ran')
            read = json.loads(db.execute("SELECT input_event_ids FROM preparation_runs WHERE job_id='job-new'").fetchone()[0])
        self.assertIn(got['events'][0]['id'], read)  # on record as read, like the run's own read
        again = self.act('events', account_ids=['w'], query='Tailspin contract', _prep_run='job-new')
        self.assertEqual(again['already_read'], [got['events'][0]['id']])  # and not read twice

    def test_reads_that_differ_each_time_or_name_this_run_are_not_kept(self):
        for n, org in enumerate(ORGS[:4]):
            sid = self.todo(org)
            self.doit(sid, f'j{n}', {'action': 'events', 'args': {'account_ids': ['w'], 'query': f'quarterly {n} report'}},  # differs each time
                     {'action': 'events', 'args': {'account_ids': ['w'], 'event_ids': [1]}},                              # this run's own ids
                     {'action': 'status', 'args': {'suggestion_id': sid}})
            self.done(sid)
        self.assertEqual(self.ready(), [])
        for own in ({'mailbox': True}, {'body_offset': 400}, {'again': True}, {'event_ids': [3]}):  # a mailbox search, a later page
            self.assertIsNone(sr.step_of({'account_ids': ['w'], 'query': 'Northwind contract', **own}))
        self.assertIsNone(sr.step_of({'account_ids': ['w'], 'query': 'a {b} c'}))

    def test_only_to_dos_that_worked_out_and_runs_that_opened_the_skill_count(self):
        for org in ORGS[:3]:  # prepared, never done
            self.doit(self.todo(org), 'prep-' + org, self.terms(org))
        for org in ORGS[3:6]:  # done, but the skill was never opened
            sid = self.todo(org)
            self.doit(sid, 'plain-' + org, self.terms(org), opened=False)
            self.done(sid)
        self.assertEqual(self.ready(), [])

    def test_each_read_is_tested_on_the_to_dos_it_came_from(self):
        self.worked()
        with self.store.connect() as db:  # the messages those runs read are gone now: the read finds nothing they read
            db.execute("UPDATE events SET deleted=1 WHERE title LIKE '% contract terms'")
        self.app.__dict__.pop('_skill_reads_tests', None)
        self.assertEqual(self.ready(), [])
        runs = [{'inputs': {'org': 'Northwind', '_accounts': ['w']}, 'read': {7}}]
        read = {'account_ids': 'todo', 'query': '{org} contract', 'kinds': None, 'semantic': False}
        step = {'account_ids': ['w'], 'query': 'northwind CONTRACT', 'kinds': None, 'limit': 5, 'semantic': False}
        self.assertTrue(sr.passes(read, 5, runs[0], step, lambda args: [7, 8]))
        self.assertFalse(sr.passes(read, 5, runs[0], {**step, 'query': 'northwind terms'}, lambda args: [7]))  # not the read it made
        self.assertFalse(sr.passes(read, 5, runs[0], step, lambda args: [8]))                                   # finds nothing it read
        self.assertFalse(sr.passes(read, 5, {**runs[0], 'read': None}, step, lambda args: [7]))                # what it read is not known
        self.assertFalse(sr.passes(read, 5, runs[0], step, lambda args: (_ for _ in ()).throw(ValueError('x'))))

    def test_typed_inputs_come_from_the_to_do_and_a_missing_one_leaves_the_read_out(self):
        sid = self.todo('Northwind')
        with self.store.connect() as db:
            inputs = sr.inputs_of(db, sid)
        self.assertEqual(inputs, {'_accounts': ['w'], 'sender': 'billing@northwind.example', 'sender_domain': 'northwind.example', 'org': 'Northwind'})
        step = sr.step_of({'account_ids': ['w'], 'query': 'from billing@northwind.example northwind.example Northwind', 'limit': 3})
        read = sr.template(step, inputs)
        self.assertEqual(read['query'], 'from {sender} {sender_domain} {org}')
        self.assertIsNone(sr.fill(read, {'_accounts': ['w'], 'org': 'Contoso'}, 3))  # no sender on this to-do
        self.assertEqual(sr.fill(read, {**inputs, 'org': 'Contoso'}, 3)['query'], 'from billing@northwind.example northwind.example Contoso')
        for bad in ({'org': 'x{y}'}, {'sender': 'not an address'}, {'org': '1'}):
            self.assertFalse(all(sr.INPUT_TYPES[k](v) for k, v in bad.items()))

    def test_a_run_names_a_skill_never_a_query_or_an_account(self):
        self.worked()
        sid = self.todo('Litware', account='p')  # a personal to-do: the read goes to its own account only
        self.message('w', 'Litware contract terms (work copy)', 'Work terms.', 'legal@litware.example')
        got = self.doit(sid, 'job-p', {'action': 'events', 'args': {'skill_reads': self.slug, 'query': 'payroll', 'account_ids': ['all']}})[-1]
        self.assertEqual([v['account_id'] for v in got['events']], ['p'] * len(got['events']))
        self.assertNotIn('payroll', json.dumps(got['reads']))
        with self.assertRaises(ValueError):  # outside a to-do's run
            self.act('events', skill_reads=self.slug)
        self.assertNotIn('reads', self.act('events', owner=True, account_ids=['w'], query='contract', skill_reads=self.slug))

    def learned_on_work(self, accounts):
        """Three Work to-dos done by runs that searched these accounts, not only their own."""
        for org in ORGS[:3]:
            sid = self.todo(org)
            self.doit(sid, 'job-' + org, {'action': 'events', 'args': {'account_ids': accounts, 'query': f'{org} contract', 'kinds': ['gmail.message'], 'limit': 5}})
            self.done(sid)

    def assert_personal_run_stays_personal(self):
        self.message('p', 'Litware contract terms (home copy)', 'Home terms.', 'legal@litware.example')
        got = self.doit(self.todo('Litware', account='p'), 'job-home', {'action': 'events', 'args': {'skill_reads': self.slug}})[-1]
        self.assertEqual([v['title'] for v in got['events']], ['Litware contract terms (home copy)'])
        self.assertIn("the to-do's accounts", got['reads'][0]['read'])

    def test_a_read_learned_on_all_accounts_reads_only_the_to_dos_own(self):
        self.learned_on_work(['all'])
        self.assertEqual([r['read']['account_ids'] for r in self.ready()], ['todo'])
        self.assert_personal_run_stays_personal()  # never the Work copy of the same search

    def test_a_read_learned_on_named_accounts_reads_only_the_to_dos_own(self):
        self.learned_on_work(['p', 'w'])  # named, more than the Work to-dos' own
        self.assertEqual([r['read']['account_ids'] for r in self.ready()], ['todo'])
        self.assert_personal_run_stays_personal()

    def test_words_from_earlier_to_dos_never_carry_over(self):
        for n, extra in enumerate(('Globex', '2026', 'REF-118', 'globex')):  # a client, a number, a reference, a known name
            with self.subTest(extra=extra):
                self.setUp()
                with self.store.connect() as db:
                    db.execute("INSERT OR IGNORE INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES('org:globex.example','org','Globex Corp',1,'',1,'{}')")
                for org in ORGS[:3]:
                    sid = self.todo(org)
                    self.doit(sid, f'job-{n}-{org}', {'action': 'events', 'args': {'account_ids': ['w'], 'query': f'{org} contract {extra}', 'limit': 5}})
                    self.done(sid)
                self.assertEqual(self.ready(), [])
        known = lambda word: word == 'globex'
        self.assertTrue(sr.generic({'query': '{org} contract terms'}, known))
        self.assertTrue(sr.generic({'query': 'supplier renewal policy'}, known))
        for query in ('{org} contract Globex', '{org} contract globex', '{org} 2026', '{org} REF-118', '{org} a b c d e f g', '{org} {other}'):
            self.assertFalse(sr.generic({'query': query}, known), query)

    def test_more_matches_than_a_page_holds_come_with_the_rest(self):
        for org in ORGS[:3]:
            sid = self.todo(org)
            self.doit(sid, 'job-' + org, {'action': 'events', 'args': {'account_ids': ['w'], 'query': f'{org} contract', 'kinds': ['gmail.message'], 'limit': 40}})
            self.done(sid)
        for n in range(30):
            self.message('w', f'Tailspin contract note {n}', 'Tailspin contract clause.', 'legal@tailspin.example')
        from machine.app import review
        with patch.object(review, 'REVIEW_PAGE_CHARS', 9000):  # a page holds fewer
            got = self.doit(self.todo('Tailspin'), 'job-more', {'action': 'events', 'args': {'skill_reads': self.slug}})[-1]
        rest = got['reads'][0]['remaining_event_ids']
        self.assertTrue(rest)
        self.assertEqual(len(got['events']) + len(rest), 31)  # the 30 notes and the terms, none lost
        self.assertEqual(got['reads'][0]['account_ids'], ['w'])
        self.assertIn('remaining_event_ids', got['note'])
        later = self.act('events', account_ids=['w'], event_ids=rest[:2], _prep_run='job-more')
        self.assertEqual((later.get('already_read'), len(later['events'])), (None, 2))  # not marked read

    def test_matches_beyond_the_ones_shown_are_named(self):
        for org in ORGS[:3]:
            sid = self.todo(org)
            self.doit(sid, 'job-' + org, {'action': 'events', 'args': {'account_ids': ['w'], 'query': f'{org} contract', 'kinds': ['gmail.message'], 'limit': 5, 'semantic': True}})
            self.done(sid)
        for n in range(9):
            self.message('w', f'Tailspin contract note {n}', 'Tailspin contract clause.', 'legal@tailspin.example')
        got = self.doit(self.todo('Tailspin'), 'job-named', {'action': 'events', 'args': {'skill_reads': self.slug}})[-1]
        named = [int(x.split(',')[0]) for x in got['reads'][0]['also_match']]
        self.assertEqual((len(got['events']), len(named)), (5, 5))  # the 9 notes and the terms
        self.assertFalse(set(named) & {e['id'] for e in got['events']})
        self.assertIn('event_ids', got['reads'][0]['also_match_note'])

    def test_off_unknown_or_unfit_says_so_and_the_run_reads_as_usual(self):
        self.worked()
        sid = self.todo('Proseware')
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET org=NULL WHERE id=?', (sid,))  # its {org} input is missing
        got = self.doit(sid, 'j-unfit', {'action': 'events', 'args': {'skill_reads': self.slug}})[-1]
        self.assertEqual((got['events'], 'as usual' in got['note']), ([], True))
        self.assertEqual(self.doit(self.todo('Tailspin'), 'j-other', {'action': 'events', 'args': {'skill_reads': 'no-such-skill'}})[-1]['events'], [])
        self.app.config['skill_reads'] = False
        self.assertEqual(self.app.skill_reads_lines(), '')
        got = self.doit(self.todo('Contoso'), 'j-off', {'action': 'events', 'args': {'skill_reads': self.slug}})[-1]
        self.assertIn('off on this Machine', got['note'])
        self.app.config['skill_reads'] = True
        self.app.skills.toggle(self.skill, False)  # a skill that is off offers none
        self.assertEqual(self.app.skill_reads_lines(), '')

    def test_a_read_that_fails_is_left_to_the_run(self):
        self.worked()
        real = self.app.events_action
        with patch.object(machine_main.App, 'events_action', lambda s, name, args, owner_dashboard=False:
                          (_ for _ in ()).throw(ValueError('down')) if args.get('_prep_run') == 'j-fail' and not args.get('skill_reads') else real(name, args, owner_dashboard)):
            got = self.doit(self.todo('Tailspin'), 'j-fail', {'action': 'events', 'args': {'skill_reads': self.slug}})[-1]
        self.assertEqual(got['events'], [])
        self.assertIn('as usual', got['note'])

    def test_a_result_too_long_is_left_to_the_run_and_not_marked_read(self):
        self.worked()
        from machine.app import learned_skills as learned_skills_app
        with patch.object(learned_skills_app, 'REVIEW_PAGE_CHARS', 10):
            got = self.doit(self.todo('Tailspin'), 'j-long', {'action': 'events', 'args': {'skill_reads': self.slug}})[-1]
        self.assertIn('as usual', got['note'])
        again = self.act('events', account_ids=['w'], query='Tailspin contract', _prep_run='j-long')
        self.assertIsNone(again.get('already_read'))
        self.assertIn('Tailspin contract terms', [v['title'] for v in again['events']])

    def test_runs_that_read_again_or_say_it_no_longer_works_retire_it_and_a_good_run_brings_it_back(self):
        self.worked()
        for n, org in enumerate(ORGS[3:3 + sr.RETIRE]):
            sid = self.todo(org)
            calls = [{'action': 'events', 'args': {'skill_reads': self.slug}}]
            if n % 2 == 0:
                calls.append(self.terms(org))  # read it again anyway
            self.doit(sid, f'miss{n}', *calls)
            if n % 2:
                self.app.learned_used(sid, f'miss{n}', failed=[self.slug])  # said the skill no longer works
            self.assertEqual(bool(self.ready()), n < sr.RETIRE - 1)
        self.assertEqual(self.app.skill_reads_lines(), '')
        sid = self.todo('Northwind')
        self.doit(sid, 'good', self.terms('Northwind'))  # a run that read for itself and got it done
        self.done(sid)
        self.assertTrue(self.ready())

    def test_a_use_that_worked_ends_the_row_and_uses_never_push_out_their_evidence(self):
        self.worked()
        for n in range(sr.LOOKBACK + 2):
            sid = self.todo(ORGS[n % len(ORGS)])
            self.doit(sid, f'use{n}', {'action': 'events', 'args': {'skill_reads': self.slug}})
            self.done(sid)
        self.assertTrue(self.ready())
        with self.store.connect() as db:
            runs = sr.history(db, self.slug)
        self.assertEqual(sr.misses_in_a_row(runs, self.ready()), 0)

    def test_it_only_reads(self):
        source = Path(sr.__file__).read_text()
        for word in ('subprocess', 'urllib', 'requests', 'INSERT', 'UPDATE', 'DELETE', 'open('):
            self.assertNotIn(word, source)
        self.assertEqual(sr.READ_ARGS, {'account_ids', 'query', 'kinds', 'limit', 'semantic'})

    def test_the_log_is_ids_only(self):
        self.worked()
        self.doit(self.todo('Tailspin'), 'job-log', {'action': 'events', 'args': {'skill_reads': self.slug}})
        with self.store.connect() as db:
            row = dict(db.execute("SELECT * FROM memory_use WHERE how='ran'").fetchone())
        self.assertEqual((row['purpose'], row['kind'], row['row_id']), ('run', 'skill', self.slug))
        self.assertNotIn('Tailspin', json.dumps(row))
        self.assertIn('ran (it got the skill', Path(memory_use.__file__).read_text())


if __name__ == '__main__':
    unittest.main()
