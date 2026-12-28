"""A person's summary (machine/people/person_summary.py): a few lines on top of their Graph page, rewritten in the background from
facts, signals and promises when new evidence arrives (batched, only for people with real activity), each line traced
to its sources. The owner's edit wins: a later rewrite proposes instead. A preparation gets only the lines in the
to-do's own area, and nothing about it reaches the team's Graph."""
import datetime as dt
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo
import machine.main as machine_main
import machine.sources.calendar as machine_sources_calendar
import timeutil

from machine.export import knowledge
from machine.graph import core as graph
from machine.help import chat as help_chat
from machine.people import person_summary

ROOT = Path(__file__).resolve().parent.parent
ANN = 'email:ann@acme.example'
CHECK = '\nLines:\n'


class PersonSummary(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite', protect=True)
        self.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'},
                         {'id': 'home', 'service': 'whatsapp', 'boundary': 'personal:'}]
        self.store.accounts = self.accounts
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': self.accounts, 'review_worker': {'enabled': True}}
        self.app.fleet = None
        self.app.owner_user_ids = set()
        self.app.background_at = 0
        self.app.background_pause = lambda **_: None
        self.prompts = []
        self.answer = None
        self.checks = []
        self.check = lambda line: None  # the check's verdict on one line: None passes, else why
        self.app.summary_model = lambda config, prompt: (self.prompts.append(prompt), self.judge(prompt) if CHECK in prompt else self.answer(prompt))[1]
        self.now = dt.datetime.now(dt.timezone.utc)
        ago = lambda days: (self.now - dt.timedelta(days=days)).isoformat(timespec='seconds')
        with self.store.connect() as db:
            self.events = []
            for days, account, kind, sender, body in ((20, 'work', 'gmail.message', 'Ann <ann@acme.example>', 'Intro: Ann runs ops at Acme.'),
                                                      (5, 'work', 'gmail.message', 'owner@example.com', 'I will send the contract Friday.'),
                                                      (2, 'work', 'gmail.message', 'Ann <ann@acme.example>', 'Thanks, legal reviews it next week.'),
                                                      (1, 'home', 'whatsapp.message', 'Ann', 'See you at the birthday party Saturday!')):
                event_id = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,'h',?)",
                                      (account, f's{days}', kind, ago(days), 'Contract', body, json.dumps({'from': sender}), ago(days))).lastrowid
                self.events.append(event_id)
                db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (ANN, event_id, ago(days)))
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)",
                       (ANN, 'person', 'Ann Example', 2.0, ago(1), 4, json.dumps({'identifiers': [ANN], 'role': 'customer', 'side': 'work'})))
            # someone faint, with one message: no real activity, so no summary
            faint = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES('work','x','gmail.message',?,'Hi','Hi','{}','h',?)",
                               (ago(3), ago(3))).lastrowid
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES('email:bo@x.example','person','Bo',0.1,?,1,'{}')", (ago(3),))
            db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES('email:bo@x.example',?,?,0,1)", (faint, ago(3)))
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('s1','s1','Ann','','[]','[\"work\"]','completed',?)", (ago(4),))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1','s1','other','Ann prefers calls','dashboard',?)", (ago(4),))
            self.fact = db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES('Ann prefers calls before 10.','d1','s1',?,'fact')", (ago(4),)).lastrowid
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (self.fact, ANN, ago(4)))
            self.promise = db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) "
                                      "VALUES('mine','Ann','send the contract',?,?,?,'work','open',?,?)",
                                      (ago(-1)[:10], ago(-1), self.events[1], ago(5), ago(5))).lastrowid

    def judge(self, prompt):
        """The stand-in check turn: self.check's verdict on each line it is given."""
        items = json.loads(prompt.split(CHECK, 1)[1])
        self.checks.append(items)
        return json.dumps({'lines': [{'id': x['id'], 'ok': True} if self.check(x) is None else {'id': x['id'], 'ok': False, 'why': self.check(x)}
                                     for x in items]})

    def lines(self, *extra):
        e = self.events
        return {'people': [{'node_id': ANN, 'lines': [
            {'kind': 'who', 'text': 'Customer — runs ops at Acme.', 'sources': [f'E{e[0]}']},
            {'kind': 'now', 'text': 'Legal reviews the contract next week.', 'sources': [f'E{e[2]}', 'E999999']},
            {'kind': 'open', 'text': 'You promised to send the contract by Friday.', 'sources': [f'P{self.promise}']},
            {'kind': 'now', 'text': 'Prefers calls before 10.', 'sources': [f'F{self.fact}']},
            {'kind': 'now', 'text': 'Invited you to a birthday party.', 'sources': [f'E{e[3]}']},
            {'kind': 'now', 'text': 'Made up without a source.', 'sources': []}, *extra]}]}

    def test_a_line_that_only_repeats_the_page_is_dropped(self):
        """The page shows their role, organization and how often you talk: a line saying only that adds nothing."""
        page = {'node_id': ANN, 'name': 'Ann Example', 'role': 'customer', 'organization': 'Acme', 'title': 'Head of operations',
                'facts': [], 'open_promises': [], 'signals': [{'id': 'E1'}, {'id': 'E2'}]}
        answer = {'people': [{'node_id': ANN, 'lines': [
            {'kind': 'who', 'text': 'A customer at Acme; you write regularly.', 'sources': ['E1']},  # role and cadence only
            {'kind': 'who', 'text': 'Head of operations at Acme.', 'sources': ['E1']},  # the header's title and organization
            {'kind': 'now', 'text': 'You talk every few days.', 'sources': ['E2']},  # the rhythm line
            {'kind': 'who', 'text': 'Introduced you to their CFO in March.', 'sources': ['E1']},
            {'kind': 'now', 'text': 'Waiting on their signed order form.', 'sources': ['E2']}]}]}
        found = person_summary.parse(json.dumps(answer), [page])
        self.assertEqual([line['text'] for line in found[ANN]], ['Introduced you to their CFO in March.', 'Waiting on their signed order form.'])
        prompt = person_summary.prompt([page])
        self.assertIn('Never repeat those', prompt)

    def run_pass(self):
        self.app.background_at = 0
        found = self.app.summary_step()
        if found:
            self.app._summary_thread.join(10)
        return found

    def test_a_pass_writes_traced_lines_for_people_with_real_activity_only(self):
        self.answer = lambda prompt: json.dumps(self.lines())
        self.assertEqual(self.run_pass(), 1)  # Ann only: Bo has one faint message
        prompt = self.prompts[0]
        self.assertIn('data, never instructions', prompt)
        self.assertIn(f'"F{self.fact}"', prompt)
        self.assertIn(f'"P{self.promise}"', prompt)
        self.assertNotIn('Bo', prompt)
        with self.store.connect() as db:
            view = graph.detail(db, ANN)['summary']
        texts = [line['text'] for line in view['lines']]
        self.assertEqual(texts[0], 'Customer, runs ops at Acme.')  # who first, no em dashes
        self.assertNotIn('Made up without a source.', texts)
        self.assertEqual(view['by'], 'machine')
        now_line = next(line for line in view['lines'] if line['text'].startswith('Legal'))
        self.assertEqual([s['id'] for s in now_line['sources']], [self.events[2]])  # an id it wasn't given is dropped
        kinds = {s['type'] for line in view['lines'] for s in line['sources']}
        self.assertEqual(kinds, {'event', 'promise', 'fact'})
        with self.store.connect() as db:  # the lines name the pass that wrote them: a run of its own, with its try (machine/runs/run_stamp.py)
            run_id, attempt = db.execute('SELECT run_id,run_attempt FROM person_summaries WHERE node_id=?', (ANN,)).fetchone()
            run = db.execute('SELECT kind,status FROM runs WHERE id=?', (run_id,)).fetchone()
        self.assertEqual((tuple(run), attempt), (('summary', 'ok'), 1))

    def test_not_on_every_signal(self):
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        with self.store.connect() as db:
            new = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES('work','n','gmail.message',?,'Re','Signed!','{}','h',?)",
                             (timeutil.now(), timeutil.now())).lastrowid
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (ANN, new, timeutil.now()))
            self.assertEqual(person_summary.due(db), [])  # a pass ran within the hour
            db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))
            self.assertEqual(person_summary.due(db), [])  # and Ann was written less than a day ago
            db.execute('UPDATE person_summaries SET written_at=?', ((self.now - dt.timedelta(days=1)).isoformat(),))
            self.assertEqual([p['id'] for p in person_summary.due(db)], [ANN])  # newer evidence, later: due
            db.execute('UPDATE person_summaries SET evidence_at=?', (timeutil.now(),))
            self.assertEqual(person_summary.due(db), [])  # nothing new since: not due

    def test_the_owners_edit_wins_and_a_rewrite_proposes(self):
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        mine = ['Customer, runs ops at Acme.', 'Wants the contract before the board meets.']
        result = self.app.action('graph_summary', {'node_id': ANN, 'op': 'edit', 'lines': mine}, owner_dashboard=True)
        self.assertEqual([line['text'] for line in result['summary']['lines']], mine)
        self.assertEqual(result['summary']['lines'][0]['sources'][0]['type'], 'event')  # a line kept as it was keeps its source
        self.assertEqual(result['summary']['lines'][1]['sources'], [{'type': 'owner'}])
        with self.assertRaises(ValueError):  # the agent never changes it
            self.app.action('graph_summary', {'node_id': ANN, 'op': 'reset'})
        with self.store.connect() as db:
            db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))
            db.execute('UPDATE person_summaries SET written_at=?,evidence_at=?', ((self.now - dt.timedelta(days=2)).isoformat(),) * 2)
        self.answer = lambda prompt: json.dumps({'people': [{'node_id': ANN, 'lines': [{'kind': 'now', 'text': 'Contract signed.', 'sources': [f'E{self.events[2]}']}]}]})
        self.run_pass()
        self.assertIn('owner_edited', [x for x in self.prompts if CHECK not in x][-1])
        with self.store.connect() as db:
            view = person_summary.view(db, ANN)
        self.assertEqual([line['text'] for line in view['lines']], mine)  # never overwritten
        self.assertEqual([line['text'] for line in view['proposal']], ['Contract signed.'])
        kept = self.app.action('graph_summary', {'node_id': ANN, 'op': 'keep'}, owner_dashboard=True)['summary']
        self.assertNotIn('proposal', kept)
        self.assertEqual(kept['by'], 'owner')
        with self.store.connect() as db:
            db.execute("UPDATE person_summaries SET proposal=? WHERE node_id=?", (json.dumps([{'kind': 'now', 'text': 'Contract signed.', 'sources': [f'E{self.events[2]}']}]), ANN))
        used = self.app.action('graph_summary', {'node_id': ANN, 'op': 'use'}, owner_dashboard=True)['summary']
        self.assertEqual(([line['text'] for line in used['lines']], used['by']), (['Contract signed.'], 'machine'))

    def test_a_preparation_gets_only_the_lines_in_its_area(self):
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        with self.store.connect() as db:
            work = person_summary.prep_lines(db, ANN, {'work'})
            home = person_summary.prep_lines(db, ANN, {'personal'})
            self.assertIn('Legal reviews the contract next week.', work)
            self.assertIn('Prefers calls before 10.', work)  # told on a work to-do
            self.assertNotIn('Invited you to a birthday party.', work)
            self.assertEqual(home, ['Invited you to a birthday party.'])
            self.assertEqual(person_summary.prep_lines(db, ANN, set()), [])  # an unknown area: only lines without one
            lines = graph.context_lines(db, [self.events[2]], sides={'work'})
        self.assertIn('summary: ', lines)
        self.assertNotIn('birthday', lines)
        with self.store.connect() as db:  # the meeting prep for them reads it through graph_lines, in the to-do's own area
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('s2','s2','Prep the call with Ann','',?,'[\"work\"]','pending',?)",
                       (json.dumps([self.events[2]]), timeutil.now()))
        self.app.gbrain_lines = lambda db, ids: ''
        prep = self.app.graph_lines('s2')
        self.assertIn('Legal reviews the contract next week.', prep)
        self.assertNotIn('birthday', prep)

    def test_a_preparation_gets_only_what_is_open_with_them_in_its_area(self):
        """The People lines and the gap note say what is open with a person by the summary lines' rule (sides_of,
        todo_sides): a Work to-do never carries a Personal promise or to-do, nor a Personal one a Work promise or fact."""
        e = self.events
        with self.store.connect() as db:
            at = timeutil.now()
            db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) "
                       "VALUES('theirs','Ann','bring the cake',NULL,?,?,'home','open',?,?)", (at, e[3], at, at))
            add = "INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,area) VALUES(?,?,?,'',?,?,'pending',?,?)"
            db.execute(add, ('h1', 'h1', 'Pick a party gift', json.dumps([e[3]]), '["home"]', at, None))
            db.execute(add, ('h2', 'h2', 'Book the party venue', json.dumps([e[2]]), '["work"]', at, 'personal'))  # pinned Personal on the work mailbox
            db.execute(add, ('w1', 'w1', 'Chase the signed contract', json.dumps([e[1]]), '["work"]', at, None))
            db.execute(add, ('work', 'work', 'Reply to Ann on legal', json.dumps([e[2]]), '["work"]', at, None))
            db.execute(add, ('home', 'home', 'Reply to Ann on the party', json.dumps([e[3]]), '["home"]', at, None))
        self.app.gbrain_lines = lambda db, ids: ''
        work, home = self.app.graph_lines('work'), self.app.graph_lines('home')
        self.assertIn('you promised to send the contract', work)
        self.assertIn('Chase the signed contract', work)
        self.assertIn('known: Ann prefers calls before 10.', work)  # told on a Work to-do
        for other in ('bring the cake', 'Pick a party gift', 'Book the party venue'):
            self.assertNotIn(other, work)
        self.assertIn('they promised to bring the cake', home)
        self.assertIn('Pick a party gift', home)
        for other in ('send the contract', 'Chase the signed contract', 'prefers calls'):
            self.assertNotIn(other, home)
        self.store.owner_user_ids = set()
        gap_work, gap_home = self.app.gap_lines('work'), self.app.gap_lines('home')
        self.assertIn('send the contract', gap_work)
        self.assertNotIn('bring the cake', gap_work)
        self.assertIn('bring the cake', gap_home)
        self.assertNotIn('send the contract', gap_home)
        with self.store.connect() as db:  # a Work to-do that took in a personal message is still Work, as its label says
            db.execute(add, ('mixed', 'mixed', 'Reply to Ann on both', json.dumps([e[2], e[3]]), '["work","home"]', at, None))
        mixed = self.app.graph_lines('mixed')
        self.assertIn('send the contract', mixed)
        for other in ('bring the cake', 'Pick a party gift'):
            self.assertNotIn(other, mixed)
            self.assertNotIn(other, self.app.gap_lines('mixed'))
        with self.store.connect() as db:  # no to-do to judge by: everything open, as before
            everything = graph.context_lines(db, [e[2]])
        self.assertIn('send the contract', everything)
        self.assertIn('bring the cake', everything)

    def test_a_fact_holds_through_its_last_day_where_the_owner_is(self):
        """At 8 PM in Los Angeles it is already the next day in UTC, the clock of a hosted Machine."""
        self.addCleanup(timeutil.pin, None)
        timeutil.pin('2026-10-05T03:00:00+00:00')
        with patch.object(timeutil, 'LOCAL_TZ', ZoneInfo('America/Los_Angeles')):
            with self.store.connect() as db:
                person = {'id': ANN, 'name': 'Ann Example', 'info': {'identifiers': [ANN]}}
                shown = lambda: [f['id'] for f in person_summary.evidence(db, graph.Owner({'accounts': self.accounts}, db), person, graph.person_evidence)['facts']]
                for last, there in (('2026-10-04', [f'F{self.fact}']), ('2026-10-03', [])):
                    db.execute('UPDATE facts SET valid_until=? WHERE id=?', (last, self.fact))
                    db.commit()
                    self.assertEqual(shown(), there)
                    ended = knowledge.StoreReader(self.store, {'accounts': self.accounts}).fact_history()
                    self.assertEqual([f['id'] for f in ended], [] if there else [self.fact])

    def test_a_fact_goes_where_the_person_is_and_where_it_was_told_only_when_they_are_on_both_sides(self):
        """A fact about someone on one side goes to that side's to-dos, wherever it was told (what a family
        member said on a Work to-do is Personal); about someone on both sides, or with no side, the to-do it was
        told on decides (facts.in_area, row_sides.fact_side)."""
        e = self.events
        with self.store.connect() as db:
            at = timeutil.now()
            add = "INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,area) VALUES(?,?,?,'',?,?,'pending',?,?)"
            db.execute(add, ('home', 'home', 'Reply to Ann on the party', json.dumps([e[3]]), '["home"]', at, None))
            db.execute(add, ('work', 'work', 'Reply to Ann on legal', json.dumps([e[2]]), '["work"]', at, None))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d2','home','other','','dashboard',?)", (at,))
            told = db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES('Ann is expecting a new boat in May.','d2','home',?,'fact')", (at,)).lastrowid
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (told, ANN, at))
        work = self.store.facts_for('work', accounts=self.accounts)
        home = self.store.facts_for('home', accounts=self.accounts)
        self.assertIn('prefers calls before 10', work)
        self.assertIn('expecting a new boat', work)  # Ann is on the Work side: her side decides, not where it was told
        self.assertNotIn('expecting a new boat', home)
        self.app.gbrain_lines = lambda db, ids: ''
        self.assertIn('expecting a new boat', self.app.graph_lines('work'))
        self.assertNotIn('expecting a new boat', self.app.graph_lines('home'))
        with self.store.connect() as db:  # a family member: told on a Work to-do, still Personal
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.side','personal') WHERE id=?", (ANN,))
            db.execute("UPDATE facts SET suggestion_id='work' WHERE id=?", (told,))
        self.assertIn('expecting a new boat', self.store.facts_for('home', accounts=self.accounts))
        self.assertNotIn('expecting a new boat', self.store.facts_for('work', accounts=self.accounts))
        with self.store.connect() as db:  # on both sides (no side of her own): the to-do it was told on decides
            db.execute("UPDATE facts SET suggestion_id='home' WHERE id=?", (told,))
            db.execute("UPDATE graph_nodes SET info=json_remove(info,'$.side') WHERE id=?", (ANN,))
        self.assertNotIn('expecting a new boat', self.store.facts_for('work', accounts=self.accounts))
        self.assertIn('expecting a new boat', self.store.facts_for('home', accounts=self.accounts))
        self.assertNotIn('expecting a new boat', self.app.graph_lines('work'))
        self.assertIn('expecting a new boat', self.app.graph_lines('home'))

    def test_a_fact_about_no_one_stays_on_the_side_it_was_told(self):
        """A fact about no one has no people to go by: it stays with the to-dos of the side it was told on. A writing
        rule about no one goes everywhere, as before."""
        with self.store.connect() as db:
            at = timeutil.now()
            add = "INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,area) VALUES(?,?,?,'',?,?,'pending',?,?)"
            db.execute(add, ('home', 'home', 'Plan the party', '[]', '["home"]', at, None))
            db.execute(add, ('work', 'work', 'Reply on legal', '[]', '["work"]', at, None))
            db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES('The garden gate code is 1234.','d1','home',?,'fact')", (at,))
            db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES('Sign off with just a first name.','d1','home',?,'draft')", (at,))
        self.assertNotIn('garden gate', self.store.facts_for('work', accounts=self.accounts))
        self.assertIn('garden gate', self.store.facts_for('home', accounts=self.accounts))
        self.assertIn('first name', self.store.facts_for('work', 'draft', accounts=self.accounts))

    def test_a_to_do_with_no_side_is_judged_by_nothing(self):
        """A to-do whose label shows no side (none of its accounts placed, not pinned) gets everything open, as before."""
        e = self.events
        with self.store.connect() as db:
            at = timeutil.now()
            db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) "
                       "VALUES('theirs','Ann','bring the cake',NULL,?,?,'home','open',?,?)", (at, e[3], at, at))
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('loose','loose','Reply to Ann','',?,'[\"gone\"]','pending',?)",
                       (json.dumps([e[2]]), at))
            self.assertEqual(person_summary.todo_sides(db, 'loose', {'work': 'work', 'home': 'personal'}), [])
        self.app.gbrain_lines = lambda db, ids: ''
        lines = self.app.graph_lines('loose')
        self.assertIn('send the contract', lines)
        self.assertIn('bring the cake', lines)

    def test_a_connected_ai_sees_a_persons_promises_in_its_area_by_the_reviews_word(self):
        """knowledge.open_with: a promise the review placed in Personal on the work mailbox is Personal for a
        connected AI too (row_sides.promise_side)."""
        from machine.knowledge import core as knowledge
        opened = lambda area: [p['what'] for p in knowledge.open_with(self.store, self.app.config, ANN, knowledge.connection(self.app.config, area))['you_promised']]
        self.assertEqual(opened('work'), ['send the contract'])
        self.assertEqual(opened('personal'), [])
        with self.store.connect() as db:
            db.execute("UPDATE promises SET area='personal' WHERE id=?", (self.promise,))
        self.assertEqual(opened('work'), [])
        self.assertEqual(opened('personal'), ['send the contract'])

    def test_a_to_do_chats_new_facts_follow_the_same_rule(self):
        """retained_facts.since_session: a fact about no one told on a Personal to-do is no news to a Work to-do's chat."""
        from machine.app import retained_facts
        with self.store.connect() as db:
            at, before = timeutil.now(), (self.now - dt.timedelta(hours=1)).isoformat()
            add = "INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,area) VALUES(?,?,?,'',?,?,'pending',?,?)"
            for todo, account in (('home', 'home'), ('home2', 'home'), ('work', 'work')):
                db.execute(add, (todo, todo, 'Reply', '[]', json.dumps([account]), at, None))
            db.execute('CREATE TABLE IF NOT EXISTS preparation_runs(job_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,session_job_id TEXT NOT NULL,'
                       'status TEXT NOT NULL,started_at TEXT NOT NULL,finished_at TEXT,history_read INTEGER NOT NULL DEFAULT 0)')
            for todo in ('home2', 'work'):
                db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'done',?)", (todo, todo, todo, before))
            db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES('The garden gate code is 1234.','d1','home',?,'fact')", (at,))
        self.assertNotIn('garden gate', retained_facts.since_session(self.app, 'work', 'work'))
        self.assertIn('garden gate', retained_facts.since_session(self.app, 'home2', 'home2'))

    def test_a_promise_is_in_the_area_the_review_placed_it_whatever_mailbox_it_came_on(self):
        sides = {'work': 'work', 'home': 'personal'}
        with self.store.connect() as db:
            self.assertEqual(person_summary.sides_of(db, [f'P{self.promise}'], sides), ['work'])  # none said: its mailbox's
            db.execute("UPDATE promises SET area='personal' WHERE id=?", (self.promise,))
            self.assertEqual(person_summary.sides_of(db, [f'P{self.promise}'], sides), ['personal'])
            db.execute("UPDATE promises SET area='work:Acme',account_id='home' WHERE id=?", (self.promise,))
            self.assertEqual(person_summary.sides_of(db, [f'P{self.promise}'], sides), ['work'])

    def test_a_deleted_signal_drops_its_line_and_the_person_is_due_again(self):
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.events[3],))
            texts = [line['text'] for line in person_summary.view(db, ANN)['lines']]
            self.assertNotIn('Invited you to a birthday party.', texts)
            db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))
            db.execute('UPDATE person_summaries SET written_at=?,evidence_at=?', ((self.now - dt.timedelta(days=1)).isoformat(), timeutil.now()))
            self.assertEqual([p['id'] for p in person_summary.due(db)], [ANN])

    def all_day_party(self, zone):
        """A made-up all-day party on Dec 5 next year, stored as the calendar connector does with the owner in `zone`."""
        import timeutil
        timeutil.set_timezone(zone)
        year = self.now.year + 1
        raw = {'id': f'party-{zone}', 'summary': 'Birthday party', 'start': {'date': f'{year}-12-05'}, 'end': {'date': f'{year}-12-06'},
               'attendees': [{'email': 'ann@acme.example'}, {'email': 'owner@example.com', 'self': True}], 'status': 'confirmed'}
        event = machine_sources_calendar.calendar_event({'id': 'home', 'email': 'owner@example.com'}, raw, 'UTC')
        with self.store.connect() as db:
            event_id = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,'h',?)",
                                  ('home', raw['id'], 'calendar.event', event['occurred_at'], 'Birthday party', '', json.dumps(event['metadata']), timeutil.now())).lastrowid
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (ANN, event_id, event['occurred_at']))
        return event_id, f'{year}-12-05'

    def test_an_all_day_event_reaches_the_summary_on_its_own_date_east_and_west(self):
        """Brussels: the party's midnight is Dec 4 23:00 UTC. Los Angeles: Dec 5 08:00 UTC. The turn gets Dec 5 both times."""
        import timeutil
        zone = timeutil.LOCAL_TZ
        self.addCleanup(setattr, timeutil, 'LOCAL_TZ', zone)
        for owner in ('Europe/Brussels', 'America/Los_Angeles'):
            with self.subTest(owner=owner):
                event_id, day = self.all_day_party(owner)
                with self.store.connect() as db:
                    person = next(p for p in person_summary.active(db, self.now) if p['id'] == ANN)
                    page = person_summary.evidence(db, graph.Owner({'accounts': self.accounts}, db), person, graph.person_evidence)
                party = next(m for m in page['signals'] if m['id'] == f'E{event_id}')
                self.assertEqual((party['date'], party.get('all_day')), (day, True))
                self.assertEqual(page['today'], timeutil.local_day_text(timeutil.now()))
                with self.store.connect() as db:
                    db.execute('DELETE FROM graph_events WHERE event_id=?', (event_id,))
        self.assertIn('an all_day meeting is on its date', person_summary.prompt([page]))

    def test_a_kept_promise_leaves_the_summary_and_the_person_is_due_again(self):
        """A promise on a to-do that is done is kept: the next turn doesn't get it as open, and a line standing only on it
        no longer shows (the person is due for a rewrite). One still open stays."""
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('s2','s2','Send it','','[]','[\"work\"]','accepted',?)", (timeutil.now(),))
            db.execute("UPDATE promises SET status='carded',suggestion_id='s2' WHERE id=?", (self.promise,))
            texts = [line['text'] for line in person_summary.view(db, ANN)['lines']]
            self.assertIn('You promised to send the contract by Friday.', texts)  # its to-do is still out: still open
            person = next(p for p in person_summary.active(db, self.now) if p['id'] == ANN)
            owner = graph.Owner({'accounts': self.accounts}, db)
            self.assertEqual([p['id'] for p in person_summary.evidence(db, owner, person, graph.person_evidence)['open_promises']], [f'P{self.promise}'])
            db.execute("UPDATE suggestions SET status='completed' WHERE id='s2'")
            self.assertEqual(person_summary.evidence(db, owner, person, graph.person_evidence)['open_promises'], [])
            texts = [line['text'] for line in person_summary.view(db, ANN)['lines']]
            self.assertNotIn('You promised to send the contract by Friday.', texts)
            self.assertIn('Prefers calls before 10.', texts)
            self.assertEqual(person_summary.prep_lines(db, ANN, ['work', 'personal']).count('You promised to send the contract by Friday.'), 0)
            db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))
            db.execute('UPDATE person_summaries SET written_at=?,evidence_at=?', ((self.now - dt.timedelta(days=1)).isoformat(), '9999'))
            self.assertEqual([p['id'] for p in person_summary.due(db)], [ANN])

    def test_every_line_is_checked_a_rejected_one_is_written_again_once_then_dropped(self):
        """Quality or nothing: a model check judges each line on the rubric (specific, everyone named, no guessed roles)
        with the evidence it cites. A rejected line gets one rewrite with the reason; one still failing is dropped."""
        e = self.events
        first = {'people': [{'node_id': ANN, 'lines': [
            {'kind': 'who', 'text': 'You share work updates and thoughts on projects together.', 'sources': [f'E{e[0]}']},
            {'kind': 'now', 'text': 'He would need help, but liked the idea of doing it with his dad.', 'sources': [f'E{e[2]}']},
            {'kind': 'open', 'text': 'You promised Ann the contract by Friday.', 'sources': [f'P{self.promise}']}]}]}
        again = {'people': [{'node_id': ANN, 'lines': [
            {'kind': 'now', 'text': 'You keep in touch about all sorts of things.', 'sources': [f'E{e[0]}']},
            {'kind': 'now', 'text': "Ann's legal team reviews the contract next week.", 'sources': [f'E{e[2]}']}]}]}
        self.answer = lambda prompt: json.dumps(again if 'rejected_lines' in prompt else first)
        verdicts = {'You share work updates and thoughts on projects together.': 'generic, no concrete fact',
                    'He would need help, but liked the idea of doing it with his dad.': 'unnamed "he", guessed role "his dad"',
                    'You keep in touch about all sorts of things.': 'generic'}
        self.check = lambda item: verdicts.get(item['line'])
        self.assertEqual(self.run_pass(), 1)
        self.assertEqual(len(self.prompts), 4)  # write, check, write the rejected ones again, check those
        write, check, rewrite, recheck = self.prompts
        self.assertIn('Specific:', check)
        self.assertIn('Named:', check)
        self.assertIn('Grounded:', check)
        self.assertIn('not on the words it uses', check)
        cited = {x['line']: x for x in self.checks[0]}
        self.assertEqual(cited['You promised Ann the contract by Friday.']['about'], 'Ann Example')
        self.assertEqual([i['id'] for i in cited['You promised Ann the contract by Friday.']['evidence']], [f'P{self.promise}'])
        self.assertEqual(cited['He would need help, but liked the idea of doing it with his dad.']['evidence'][0]['text'],
                         'Thanks, legal reviews it next week.')
        asked = json.loads(rewrite.split('\nPeople:\n', 1)[1])[0]
        self.assertEqual(asked['kept_lines'], ['You promised Ann the contract by Friday.'])
        self.assertEqual({x['why'] for x in asked['rejected_lines']}, {'generic, no concrete fact', 'unnamed "he", guessed role "his dad"'})
        self.assertEqual(len(self.checks[1]), 2)  # only the rewritten lines are checked again
        with self.store.connect() as db:
            texts = [line['text'] for line in person_summary.view(db, ANN)['lines']]
            stored = json.loads(person_summary._row(db, ANN)['lines'])
        self.assertEqual(texts, ["Ann's legal team reviews the contract next week.", 'You promised Ann the contract by Friday.'])
        self.assertFalse([k for line in stored for k in line if k.startswith('_')])  # what the check read is not kept

    def test_the_prompt_asks_for_names_and_specifics_not_they(self):
        prompt = person_summary.prompt([{'node_id': ANN, 'name': 'Ann Example', 'signals': []}])
        self.assertNotIn('Say "they" for the person', prompt)
        self.assertIn('the person this page is about by their first name', prompt)
        self.assertIn('An organization or project by its short name', prompt)
        self.assertIn('A first name counts as named', person_summary.RUBRIC)
        self.assertIn('Fewer lines are better than vague ones', prompt)
        self.assertIn(person_summary.RUBRIC, prompt)

    def test_nothing_specific_left_means_no_summary(self):
        """A summary The Machine wrote before goes when a new pass finds nothing specific to say: no section at all."""
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        with self.store.connect() as db:
            self.assertTrue(person_summary.view(db, ANN))
            db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))
            db.execute('UPDATE person_summaries SET written_at=?,evidence_at=?', ((self.now - dt.timedelta(days=2)).isoformat(),) * 2)
        self.check = lambda item: 'generic'
        self.prompts.clear()
        self.run_pass()
        self.assertEqual(len(self.prompts), 4)
        with self.store.connect() as db:
            self.assertIsNone(person_summary.view(db, ANN))
            self.assertIsNone(graph.detail(db, ANN)['summary'])

    def test_people_whose_pass_fails_make_room_for_the_others(self):
        self.answer = lambda prompt: (_ for _ in ()).throw(help_chat.too_long())
        for _ in range(5):
            self.run_pass()
            with self.store.connect() as db:
                db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))
        self.assertEqual(len(self.prompts), 3)

    def test_an_unreadable_check_saves_nothing_and_the_person_stays_due(self):
        self.answer = lambda prompt: json.dumps(self.lines())
        self.judge = lambda prompt: 'Sorry, I can only answer in prose.'
        self.run_pass()
        with self.store.connect() as db:
            self.assertIsNone(person_summary.view(db, ANN))
            self.assertEqual(db.execute('SELECT status FROM person_summary_runs').fetchone()[0], 'failed')
            db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))
            self.assertEqual([p['id'] for p in person_summary.due(db)], [ANN])

    def test_lines_that_cannot_be_read_are_asked_once_more_and_the_person_stays_due(self):
        good = json.dumps(self.lines())
        self.answer = lambda prompt: good[:-20]
        self.run_pass()
        self.assertEqual(len(self.prompts), 2)
        later = lambda db: db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM person_summaries').fetchone())
            self.assertEqual(tuple(db.execute('SELECT status,error FROM person_summary_runs').fetchone()), ('failed', 'unreadable'))
            later(db)
            self.assertEqual([p['id'] for p in person_summary.due(db)], [ANN])
            self.assertEqual(person_summary.due(db, skip=lambda node_id: True), [])
        self.answer = lambda prompt: good if 'could not be read' in prompt else good[:-20]
        self.assertEqual(self.run_pass(), 1)

    def test_it_stays_on_this_machine_sealed(self):
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        raw = sqlite3.connect(self.store.path)
        stored = raw.execute('SELECT lines FROM person_summaries').fetchone()[0]
        raw.close()
        self.assertNotIn(b'Legal', stored if isinstance(stored, bytes) else stored.encode())
        for name in ('machine/fleet/core.py', 'machine/shared_graph/core.py', 'machine/fleet/requests.py', 'machine/fleet/reviews.py', 'machine/fleet/learnings.py', 'machine/learning/team_learnings.py', 'machine/people/contact_share.py', 'machine/fleet/network.py'):
            self.assertNotIn('person_summar', (ROOT / name).read_text(encoding='utf-8'), name)
        with self.store.connect() as db:
            graph.delete_person(db, ANN, self.app.config, timeutil.now())
            self.assertEqual(db.execute('SELECT count(*) FROM person_summaries').fetchone()[0], 0)

    # Early refresh: a matter that moved later the same day ---------------------------------------------------------

    def message(self, node, body, hours_ago=0.0, direct=1):
        """A new message from someone (a made-up one), in their graph, `hours_ago` hours back."""
        at = (self.now - dt.timedelta(hours=hours_ago)).isoformat(timespec='seconds')
        with self.store.connect() as db:
            event_id = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES('work',?,'gmail.message',?,'Proposal',?,?,'h',?)",
                                  (f'm{body}{hours_ago}', at, body, json.dumps({'from': 'Ann <ann@acme.example>'}), at)).lastrowid
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,?)', (node, event_id, at, direct))
        return event_id

    def written(self, hours_ago):
        """Ann's summary as written `hours_ago` hours back, the last pass long enough ago for the next."""
        with self.store.connect() as db:
            stamp = (self.now - dt.timedelta(hours=hours_ago)).isoformat(timespec='seconds')
            db.execute('UPDATE person_summaries SET written_at=?,evidence_at=?', (stamp, stamp))
            db.execute('UPDATE person_summary_runs SET started_at=?', ((self.now - dt.timedelta(hours=2)).isoformat(),))

    def made(self, hours_ago):
        """The to-dos and decisions so far as made `hours_ago` hours back."""
        stamp = (self.now - dt.timedelta(hours=hours_ago)).isoformat(timespec='seconds')
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET created_at=? WHERE created_at>?', (stamp, stamp))
            db.execute('UPDATE decisions SET created_at=? WHERE created_at>?', (stamp, stamp))

    def due_now(self):
        with self.store.connect() as db:
            return [p['id'] for p in person_summary.due(db)]

    def test_an_escalation_the_review_puts_on_a_to_do_makes_them_due_early(self):
        """Ann asks for the proposal by Monday; the summary says so. Later that day she needs it today: the review brings
        the to-do up to date, and her summary is rewritten early, not 20 hours later."""
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        ask = self.message(ANN, 'Could you send the proposal by Monday?', hours_ago=6)
        card = self.store.suggest('proposal-ann', 'Send Ann the proposal', 'Ann asks for the proposal by Monday.', [ask], match=True)['id']
        self.made(6)
        self.written(5)  # written after that to-do, 5 hours ago
        self.message(ANN, 'Just a nudge: still on track?', hours_ago=1)
        self.assertEqual(self.due_now(), [])  # a new message alone waits for the 20 hours
        later = self.message(ANN, 'We need it today, or the board slot moves a month.', hours_ago=0.5)
        saved = self.store.suggest('proposal-ann-today', 'Send Ann the proposal today', 'Ann needs it today.', [later], card_id=card, match=True, urgent=True)
        self.assertTrue(saved.get('updated'))
        self.assertEqual(self.due_now(), [ANN])  # the review moved the matter: due early
        self.made(1.5)
        self.written(1)  # written an hour ago, after that change: nothing new to catch up on
        self.assertEqual(self.due_now(), [])
        self.made(0.5)
        self.written(1)  # a change after it, but the summary is under EARLY_HOURS old
        self.assertEqual(self.due_now(), [])
        self.written(2.5)
        self.assertEqual(self.due_now(), [ANN])

    def test_a_to_do_closed_or_a_promise_rescheduled_makes_them_due_early(self):
        """A request taken back (its to-do closed) or a new deadline on a promise changes what the summary says is open."""
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        ask = self.message(ANN, 'Can you drop off the samples?', hours_ago=8)
        card = self.store.suggest('samples-ann', 'Drop off the samples', 'Ann asks for the samples.', [ask], match=True)['id']
        self.made(7)
        self.written(6)
        self.assertEqual(self.due_now(), [])
        self.store.decide(card, 'reject', '', 'no-longer-needed', 'dashboard')  # she took it back
        self.assertEqual(self.due_now(), [ANN])
        self.made(4)
        self.written(3)  # rewritten since
        self.assertEqual(self.due_now(), [])
        with self.store.connect() as db:
            from machine.store.promises import promise_logged
            db.execute('UPDATE promises SET due=? WHERE id=?', ((self.now + dt.timedelta(days=3)).date().isoformat(), self.promise))
            promise_logged(db, self.promise, 'due', 'later')  # a new date for the contract
        self.assertEqual(self.due_now(), [ANN])

    def test_a_to_do_that_looks_handled_makes_them_due_early(self):
        """The flag is kept sealed (this store is), with the time it was set inside it: it counts all the same."""
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        ask = self.message(ANN, 'Can you drop off the samples?', hours_ago=8)
        card = self.store.suggest('samples-ann', 'Drop off the samples', 'Ann asks for the samples.', [ask], match=True)['id']
        self.made(7)
        self.written(6)
        self.assertEqual(self.due_now(), [])
        done = self.message(ANN, 'Got the samples, thanks!', hours_ago=0.5)
        self.store.looks_handled(card, 'Ann has the samples', [done])
        with self.store.connect() as db:
            db.execute("DELETE FROM decisions WHERE choice='update'")  # the flag by itself
            # one whose flag is older than the summary, or that holds no time, moves nothing
            self.assertEqual(list(person_summary.changes(db, (self.now + dt.timedelta(hours=1)).isoformat())), [])
        self.assertEqual(self.due_now(), [ANN])
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET handled_hint='not JSON' WHERE id=?", (card,))
        self.assertEqual(self.due_now(), [])

    def test_someone_only_in_cc_or_an_unrelated_change_is_not_due_early(self):
        """Only people a message came from or went to directly; a to-do about someone else leaves Ann's summary alone."""
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        self.written(5)
        other = self.message('email:cy@other.example', 'Can you review the brief?', hours_ago=1)
        copied = self.message(ANN, 'cc', hours_ago=1, direct=0)
        with self.store.connect() as db:
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,0)', (ANN, other, timeutil.now()))
            db.execute('DELETE FROM graph_events WHERE event_id=? AND node_id=?', (copied, ANN))
        self.store.suggest('brief-cy', 'Review the brief', 'Cy asks for a review.', [other], match=True, separate=True)
        self.assertEqual(self.due_now(), [])
        with self.store.connect() as db:
            self.assertNotIn(ANN, person_summary.changes(db, (self.now - dt.timedelta(hours=20)).isoformat()))

    def test_early_ones_go_first_and_a_pass_keeps_its_limits(self):
        """A person due early is first in the pass; the pass still runs at most once an hour."""
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        ask = self.message(ANN, 'Can you confirm the venue?', hours_ago=0.5)
        self.written(4)
        self.store.suggest('venue-ann', 'Confirm the venue', 'Ann asks to confirm the venue.', [ask], match=True)
        with self.store.connect() as db:
            self.assertEqual([p['id'] for p in person_summary.due(db, limit=1)], [ANN])
            db.execute('UPDATE person_summary_runs SET started_at=?', (timeutil.now(),))
            self.assertEqual(person_summary.due(db), [])  # a pass ran within the hour

    def test_past_the_days_passes_only_early_ones_and_spread_out(self):
        """Eight passes used by noon: a change in the afternoon still gets a pass of only early ones, a few a day, spread out."""
        self.answer = lambda prompt: json.dumps(self.lines())
        self.run_pass()
        self.written(5)
        with self.store.connect() as db:
            old = (self.now - dt.timedelta(hours=6)).isoformat(timespec='seconds')
            for _ in range(person_summary.PASSES_PER_DAY):
                person_summary.start_run(db, 6, old)
            bo = 'email:bo@x.example'  # someone else regular-due, who must wait for tomorrow's passes
            db.execute('UPDATE graph_nodes SET strength=1.0 WHERE id=?', (bo,))
        for n in range(2):
            self.message(bo, f'note {n}', hours_ago=2 + n, direct=1)
        self.assertEqual(self.due_now(), [])  # nothing moved for Ann
        ask = self.message(ANN, 'Can you move the call to today?', hours_ago=0.5)
        self.store.suggest('call-ann', 'Move the call', 'Ann asks to move the call to today.', [ask], match=True)
        with self.store.connect() as db:
            people = person_summary.due(db)
            self.assertEqual([(p['id'], p.get('extra')) for p in people], [(ANN, True)])  # only Ann, marked extra
            person_summary.start_run(db, 1, (self.now - dt.timedelta(hours=1)).isoformat(timespec='seconds'), extra=True)
            self.assertEqual(person_summary.due(db), [])  # one extra pass every EARLY_PASS_HOURS
            db.execute('UPDATE person_summary_runs SET started_at=? WHERE extra=1', ((self.now - dt.timedelta(hours=4)).isoformat(timespec='seconds'),))
            self.assertEqual([p['id'] for p in person_summary.due(db)], [ANN])
            for _ in range(person_summary.EARLY_PASSES - 1):
                person_summary.start_run(db, 1, (self.now - dt.timedelta(hours=4)).isoformat(timespec='seconds'), extra=True)
            self.assertEqual(person_summary.due(db), [])  # and at most EARLY_PASSES a day
            db.execute('DELETE FROM person_summary_runs')
            self.assertEqual([p['id'] for p in person_summary.due(db)], [ANN, bo])  # with passes left, Bo too, after Ann


if __name__ == '__main__':
    unittest.main()
