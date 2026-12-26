import contextlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from machine.main import App, Store
from machine.store import card_explanations, events
from machine.learning import memory_use
from machine.runs import preparation_state
from machine.shared_graph import core as shared_graph
from machine.timeutil import now


class CardExplanations(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store = Store(Path(folder.name) / 'events.sqlite', protect=True)
        self.app = object.__new__(App)
        self.app.store = self.store
        self.store.config = self.app.config = {'accounts': [{'id': 'work', 'scope': 'work'}, {'id': 'home', 'scope': 'personal'}],
                                                'openclaw_workspace': folder.name}
        self.store.accounts = self.app.config['accounts']
        self.current = self.message('work', 'current', 'Please propose a different rehearsal day.')
        self.why = 'The accompanist is away until Thursday.'
        self.older = self.message('work', 'earlier', self.why)
        self.other = self.message('home', 'other', 'The group meets at a private address.')
        self.sid = self.store.suggest('rehearsal', 'Offer another day', 'Find a time that works.', [self.current], work=True)['id']
        self.job = self.start([self.current, self.older, self.other])

    def message(self, account, key, body):
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': key, 'kind': 'gmail.message', 'occurred_at': now(),
                                             'title': 'Rehearsal', 'body': body, 'metadata': {'thread_id': key}, 'deleted': False}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, key)).fetchone()[0]

    def start(self, ids, feedback=''):
        self.store.decide(self.sid, 'other' if feedback else 'accept', feedback, f'accept-{feedback}', 'dashboard')
        starts = []

        def admit(request):
            starts.append(request['message'])
            with self.store.connect() as db:
                preparation_state.same_start(db, {**request, '_input_event_ids': ids}, now())
            return {'status': 'admitted'}

        self.app.preparation_step(admit)
        self.assertIn('Usually leave explanation out', starts[0])
        with self.store.connect() as db:
            return db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]

    def prepare(self, **why):
        args = {'suggestion_id': self.sid, 'job_id': self.job, 'body': 'Suggest Friday for rehearsal.',
                'outcome': 'needs_you', 'needs': 'review the plan'}
        if why:
            args['explanation'] = why
        return self.app.action('prepare', args)

    def shown(self):
        with self.store.connect() as db:
            card = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone(), preparation_status='done')
        card_explanations.attach(self.store, [card])
        return card.get('explanation')

    def private(self):
        with self.store.connect() as db:
            shared_graph.ensure(db)
            row = db.execute('SELECT kind,metadata FROM events WHERE id=?', (self.older,)).fetchone()
            thread = shared_graph.thread_of(row['kind'], json.loads(row['metadata']), self.older)
            db.execute("INSERT INTO share_threads(thread,hand,at) VALUES(?,'private',?)", (thread, now()))

    def test_grounded_message_and_later_privacy_change(self):
        self.prepare(choice='timing', event_id=self.older, quote=self.why)
        self.assertEqual(self.shown(), {'choice': 'timing', 'kind': 'message', 'id': self.older, 'quote': self.why})
        with self.store.connect() as db:
            kept = db.execute('SELECT explanation FROM preparation_runs WHERE job_id=?', (self.job,)).fetchone()[0]
            self.assertNotIn(self.why, kept)
        self.private()
        self.assertIsNone(self.shown())

    def test_a_poll_reads_the_cited_conversation_only(self):
        # The whole table of thread calls, a row at a time, held each status answer up for seconds beside a busy step
        self.prepare(choice='timing', event_id=self.older, quote=self.why)
        with self.store.connect() as db:
            shared_graph.ensure(db)
            db.executemany("INSERT INTO share_threads(thread,verdict,at) VALUES(?,'other',?)", [(f'gm:other{n}', now()) for n in range(500)])
        read, connect = [], self.store.connect

        @contextlib.contextmanager
        def counted():
            with connect() as db:
                db.row_factory = lambda cursor, row, make=db.row_factory: read.append(1) or (make(cursor, row) if make else row)
                yield db
        with mock.patch.object(self.store, 'connect', counted):
            self.assertEqual(self.shown()['id'], self.older)
        self.assertLess(len(read), 50)

    def test_the_conversations_own_call_hides_it_whatever_it_is(self):
        # looked up by its key: the same answer as with every conversation's call loaded
        self.prepare(choice='timing', event_id=self.older, quote=self.why)
        with self.store.connect() as db:
            shared_graph.ensure(db)
            row = dict(db.execute('SELECT * FROM events WHERE id=?', (self.older,)).fetchone())
        thread, shown = shared_graph.thread_of(row['kind'], json.loads(row['metadata']), self.older), set()
        for verdict in (None, 'other', 'client', 'internal', 'personal', 'sensitive'):
            for hand in (None, 'private', 'shared'):
                with self.store.connect() as db:
                    db.execute('INSERT OR REPLACE INTO share_threads(thread,verdict,hand,at) VALUES(?,?,?,?)', (thread, verdict, hand, now()))
                    for area in ('work', 'personal', None):
                        self.assertEqual(events.message_check(db, self.store.config, area, few=True)(row), events.message_check(db, self.store.config, area)(row))
                if self.shown():
                    shown.add((verdict, hand))
        self.assertEqual(shown, {(v, h) for v in (None, 'other', 'client', 'internal') for h in (None, 'shared')})

    def test_an_only_you_project_hides_it_at_the_next_poll(self):
        self.prepare(choice='timing', event_id=self.older, quote=self.why)
        self.assertTrue(self.shown())
        with self.store.connect() as db:
            project = db.execute("INSERT INTO projects(name,visibility,created_at) VALUES('Recital','only_you',?)", (now(),)).lastrowid
            db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'owner',?)", (self.older, project, now()))
        self.assertIsNone(self.shown())

    def test_cannot_cite_the_other_area_even_when_read(self):
        self.prepare(choice='channel', event_id=self.other, quote='The group meets at a private address.')
        self.assertIsNone(self.shown())

    def test_unread_message_does_not_qualify(self):
        new = self.message('work', 'new', self.why)
        self.prepare(choice='timing', event_id=new, quote=self.why)
        self.assertIsNone(self.shown())

    def test_model_text_does_not_pass_as_a_quote(self):
        self.prepare(choice='timing', event_id=self.older, quote='The accompanist secretly asked for Friday.')
        self.assertIsNone(self.shown())

    def test_unverified_quote_stays_out_of_the_preparation_journal(self):
        params = {'action': 'prepare', 'args': {'explanation': {'quote': self.why}, 'body': 'Friday works.'}}
        call = {'job_id': self.job, 'tool': 'assistant_signals', 'call_id': 'assistant_signals:' + json.dumps(params), 'params': params}
        self.app.action('preparation_tool_intent', call)
        self.app.action('preparation_tool_intent', {**call, 'call_id': 'long-call',
                        'params': {'clipped': True, 'preview': json.dumps(params), 'full': 'retained session transcript'}})
        self.app.action('preparation_tool_result', {**call, 'result': {'status': 'prepared'}})
        with self.store.connect() as db:
            rows = db.execute('SELECT params,call_id,finished_at FROM preparation_calls WHERE job_id=? ORDER BY finished_at DESC', (self.job,)).fetchall()
        self.assertEqual(len(rows), 2)
        self.assertNotIn(self.why, str([tuple(r) for r in rows]))
        self.assertEqual(json.loads(rows[0]['params'])['args'], {'body': 'Friday works.'})
        self.assertIsNotNone(rows[0]['finished_at'])

    def test_a_new_result_no_longer_shows_the_old_choice(self):
        self.prepare(choice='timing', event_id=self.older, quote=self.why)
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET body=? WHERE id=?', ('Reschedule to Wednesday.', self.sid))
        self.assertIsNone(self.shown())

    def test_a_recalled_draft_rule_has_a_stable_link_until_edited(self):
        quote = 'Keep rehearsal replies to one sentence.'
        with self.store.connect() as db:
            rule = db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES(?,?,?,?,'draft')",
                              (quote, 'verified-feedback', self.sid, now())).lastrowid
        memory_use.record(self.store, 'preparation', [['rule', rule, 'about', None, len(quote), 0]], self.job, self.sid)
        self.prepare(choice='short', quote=quote)
        self.assertEqual(self.shown(), {'choice': 'short', 'kind': 'rule', 'id': rule, 'quote': quote})
        self.store.edit_fact(rule, 'Rehearsal replies may need more than one sentence.')
        self.assertIsNone(self.shown())

    def test_a_graph_fact_can_be_cited_in_the_area_of_its_subject(self):
        node = 'email:accompanist@example.org'
        quote = 'The accompanist rehearses with this group on Fridays.'
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','Accompanist',1,1,?)",
                       (node, json.dumps({'side': 'work'})))
        fact = self.store.fact_add(node, quote)['id']
        memory_use.record(self.store, 'preparation', [['fact', fact, 'about', None, len(quote), 0]], self.job, self.sid)
        self.prepare(choice='timing', quote=quote)
        self.assertEqual(self.shown(), {'choice': 'timing', 'kind': 'fact', 'id': fact, 'quote': quote})
        with self.store.connect() as db:
            db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps({'side': 'personal'}), node))
        self.assertIsNone(self.shown())

    def test_ordinary_save_has_no_note(self):
        self.prepare()
        self.assertIsNone(self.shown())
