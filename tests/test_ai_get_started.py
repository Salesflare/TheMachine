"""Connected AIs, get_started (docs/ai-connections.md): how far a new Machine is on its way to its first to-dos, for an
AI the owner just added: mail and calendar connected, the AI model's check, the first look's counts, to-dos so far, an
ETA and one next step, from what the first look stores (review_runs, analyses, milestones). Counts only, never a
message's text, and nothing about prices or plans in anything a directory reviews."""
import datetime as dt
import json
import re

from machine import ai_access
from machine.store.first_look import note_model_check
import machine.store.review as store_review
import models
from unittest.mock import patch

from seams import flag_off, patch_everywhere
from test_ai_access import Base, a
HAS_MODEL = models.has_model

# The ChatGPT directory refuses plugins that sell or upsell inside the chat: none of these in the tool's description,
# title, results or the server's instructions
SELLING = re.compile(r'\b(price|prices|pricing|plan|plans|trial|upgrade|subscribe|subscription|paid|pay|free|billing|discount|'
                     r'checkout|purchase|buy)\b|[$€£]', re.I)


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class GetStarted(Base):
    def setUp(self):
        super().setUp()
        self.app.model_usage = None  # an API key: no usage windows (first_dig_spent counts signals)
        model = patch_everywhere(a, 'has_model', return_value=True)
        model.start()
        self.addCleanup(model.stop)
        _, tokens = self.signed_in()
        self.bearer = tokens['access_token']

    def started(self):
        error, out = self.tool(self.bearer, 'get_started')
        self.assertFalse(error, out)
        self.assertNotIn('Contract', json.dumps(out))  # counts only: never a message's subject or text
        self.assertNotIn('@', json.dumps(out))
        self.assertIsNone(SELLING.search(out['text'] + ' ' + out['next']), out)
        return out

    def test_a_failing_suggestion_never_costs_the_answer(self):
        self.app.config.pop('ai_setup')
        with patch('machine.app.ai_suggest.first_look', side_effect=ValueError('unreadable offer')), self.assertLogs('personal-assistant', 'WARNING') as log:
            self.assertIn('phase', self.started())
        self.assertIn('ai setup extra left out error=ValueError', ''.join(log.output))

    def no_todos(self):
        with self.db() as db:  # the two of every test done before the first look
            db.execute("UPDATE suggestions SET status='completed',created_at='2000-01-01T00:00:00+00:00'")

    def signals(self, n):
        self.store.commit_page('w', {}, [{'account_id': 'w', 'source_id': f'm{i}', 'kind': 'gmail.message', 'occurred_at': a.now(),
                                          'title': 'Contract', 'body': 'Body', 'metadata': {'from': 'Sam <sam@client.example>'},
                                          'deleted': False} for i in range(n)])

    def look(self, status, read, planned=40, **columns):
        """A first-look run as the review stores it: its row, and one analysis that read `read` of the waiting signals."""
        at = a.now()
        cols = {'preview': 1, 'auto': 1, 'window_hours': 168, 'planned': planned, **columns}
        with self.db() as db:
            note_model_check(db, {'model': 'openai/gpt-test', 'ok': True, 'at': at})  # a first look starts only after it passed
            ids = [r[0] for r in db.execute('SELECT id FROM events WHERE analyzed_version<version ORDER BY id LIMIT ?', (read,))]
            db.execute(f"INSERT INTO review_runs(run_id,status,started_at,updated_at,{','.join(cols)}) VALUES('r1',?,?,?,{','.join('?' * len(cols))})",
                       (status, at, at, *cols.values()))
            db.execute("INSERT INTO analyses(id,started_at,items,status,owner_session,owner_run) VALUES('an-r1',?,?,'running',?,'r1')",
                       (at, json.dumps([{'id': i, 'version': 1, 'page': 0} for i in ids]), store_review.REVIEW_SESSION_PREFIX + 'r1'))
        self.store.finish_analysis('an-r1', '', store_review.REVIEW_SESSION_PREFIX + 'r1', 'r1')
        return ids

    def finished(self, why='covered'):
        with self.db() as db:
            db.execute("UPDATE review_runs SET status='ok',finished_at=?", (a.now(),))
            db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) VALUES('first_dig_done',?,?)", (a.now(), why))

    def test_it_is_listed_first_as_read_only_and_described_without_selling(self):
        tool = next(t for t in ai_access.tool_list() if t['name'] == 'get_started')
        self.assertEqual(ai_access.tool_list()[0]['name'], 'get_started')
        self.assertTrue(tool['annotations']['readOnlyHint'])
        self.assertEqual(ai_access.TOOLS['get_started'][0], 'read')
        for text in (tool['description'], tool['title'], ai_access.INSTRUCTIONS, ai_access.TOOL_WORDS['get_started']):
            self.assertIsNone(SELLING.search(text), text)
        self.assertIn('call get_started first', ai_access.INSTRUCTIONS)
        self.assertIn("an empty list_todos doesn't mean nothing needs the owner", ai_access.INSTRUCTIONS)

    def test_without_mail_it_says_so_plainly(self):
        self.app.config['accounts'] = [{'id': 'c', 'service': 'calendar', 'email': 'pat@acme.example'}]
        out = self.started()
        self.assertEqual((out['phase'], out['mail'], out['calendar']), ('connect_mail', [], ['calendar']))
        self.assertTrue(out['text'].startswith("Mail isn't connected yet"))
        self.assertIn('connect their mail', out['next'])
        self.assertEqual([x['tool'] for x in self.activity()][-1], 'get_started')

    def test_while_it_looks_it_gives_real_counts_and_an_eta(self):
        self.no_todos()
        self.signals(38)  # 40 waiting with the two of every test
        self.look('running', 12)
        out = self.started()
        self.assertEqual((out['phase'], out['read'], out['of'], out['todos']), ('looking', 12, 40, 0))
        self.assertEqual(out['eta_minutes'], 1)  # 28 left of 40 at realistic batch time
        self.assertEqual(out['text'], "Taking a first look: 12 of 40 messages read, no to-dos yet. Check back in about 1 min. "
                                      "Calendar isn't connected.")
        self.assertEqual(out['next'], 'Check back in about 1 min.')
        self.assertEqual((out['mail'], out['model']), (['gmail'], 'ok'))

    def test_with_to_dos_while_it_looks_the_next_step_is_list_todos(self):
        self.signals(38)
        self.look('running', 12)
        out = self.started()
        self.assertEqual((out['phase'], out['todos']), ('looking', 2))
        self.assertNotIn('eta_minutes', out)
        self.assertEqual(out['next'], 'Call list_todos to show the first ones; more may follow.')

    def test_done_with_to_dos(self):
        self.signals(38)
        self.look('running', 40)
        self.finished('cards')
        out = self.started()
        self.assertEqual((out['phase'], out['read'], out['days'], out['todos']), ('done', 40, 7, 2))
        self.assertTrue(out['text'].startswith('First look done: read 40 messages from the last 7 days. 2 to-dos open.'), out['text'])
        self.assertEqual(out['next'], 'Call list_todos to show them.')

    def test_a_mailbox_with_nothing_from_the_week_is_done_not_starting(self):
        self.no_todos()
        with self.store.connect() as db:
            db.execute('DELETE FROM events')
            db.execute('DELETE FROM review_runs')
        for account in self.app.config['accounts']:
            self.store.commit_page(account['id'], {'mode': 'incremental'}, [])
        out = self.started()
        self.assertEqual((out['phase'], out['read']), ('done', 0))
        self.assertTrue(out['text'].startswith('Nothing came in over the last 7 days.'), out['text'])

    def test_done_and_empty_says_what_it_looked_at(self):
        self.no_todos()
        self.signals(38)
        self.look('running', 40)
        self.finished()
        out = self.started()
        self.assertEqual((out['phase'], out['todos']), ('done', 0))
        self.assertTrue(out['text'].startswith('Looked at 40 messages from the last 7 days: nothing needs you right now.'), out['text'])

    def test_a_work_only_connection_counts_only_its_areas_to_dos(self):
        self.signals(38)
        self.look('running', 40)
        self.finished('cards')
        _, tokens = self.signed_in(area='work')
        self.bearer = tokens['access_token']
        self.assertEqual(self.started()['todos'], 1)

    def test_without_a_to_do_it_says_the_same_as_the_page_for_a_week(self):
        self.no_todos()
        self.signals(5)
        first = self.look('running', 5)
        self.finished()
        old = (dt.datetime.fromisoformat(a.now()) - dt.timedelta(hours=30)).isoformat()
        with self.db() as db:
            db.execute('DELETE FROM deliveries')
            db.execute('DELETE FROM suggestions')
            db.execute("UPDATE milestones SET at=? WHERE name='first_dig_done'", (old,))
            db.execute('UPDATE review_runs SET started_at=?,finished_at=?', (old, old))
            db.execute('UPDATE analyses SET started_at=?,finished_at=?', (old, old))
        self.signals(8)  # more since, read by a regular review (one changed since counts once)
        with self.db() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM events WHERE analyzed_version<version')]
            db.execute("INSERT INTO analyses(id,started_at,finished_at,items,status) VALUES('an-r2',?,?,?,'complete')", (a.now(), a.now(), json.dumps([{'id': i, 'version': 1} for i in ids])))
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('look_back',?,'{\"ids\":[]}')", (a.now(),))
        out, read = self.started(), len({*first, *ids})
        self.assertEqual((out['phase'], out['read']), ('done', read))
        self.assertRegex(out['text'], rf'^Read {read} messages since \S+ \S+\. Nothing needs you so far\.')
        self.assertIn('I also looked through the past month for open questions, bills and bookings.', out['text'])

    def test_a_failed_try_says_it_tries_again(self):
        self.no_todos()
        self.signals(5)
        self.look('running', 0)
        with self.db() as db:
            db.execute("UPDATE review_runs SET status='error',error='timeout',finished_at=?", (a.now(),))
        out = self.started()
        self.assertEqual(out['phase'], 'retrying')
        self.assertGreater(out['eta_minutes'], 1)
        self.assertTrue(out['text'].startswith("The first look's last try didn't finish. It tries again by itself."), out['text'])

    def test_an_ai_model_that_failed_its_check_is_the_owners_to_fix(self):
        self.no_todos()
        self.app.config['review_worker'] = {'enabled': True}  # a hosted Machine turns reviews on by itself
        with self.db() as db:
            note_model_check(db, {'model': 'openai/gpt-test', 'ok': False, 'at': a.now(), 'error': 'Your plan is out of credits, upgrade'})
        out = self.started()
        self.assertEqual((out['phase'], out['model']), ('check_model', 'failed'))
        self.assertNotIn('credits', json.dumps(out))  # the provider's own words stay on the Machine
        self.assertIn('Settings, Model', out['text'])

    def test_unticked_access_is_named(self):
        with self.db() as db:
            db.execute("INSERT OR REPLACE INTO checkpoints(account_id,state,error) VALUES('w','{}','google_scope_not_granted')")
        self.assertIn('Gmail is missing access', self.started()['text'])

    def test_eta_matches_review_live_and_first_cards_report_with_reviews_on(self):
        with self.db() as db:
            db.execute('DELETE FROM deliveries')
            db.execute('DELETE FROM suggestions')  # a fresh Machine: no to-dos have ever been saved
        self.app.batch_review_on = lambda: False
        self.app.config['review_worker'] = {'enabled': True}
        self.signals(85)  # 87 waiting with the two of every test
        with patch_everywhere(a, 'main_model', return_value='openai/gpt-test'), \
                patch_everywhere(a, 'model_ready', return_value=True), \
                patch_everywhere(a, 'has_model', side_effect=HAS_MODEL):
            self.assertIsNone(self.app.review_step(lambda req: {'status': 'admitted'}))
            got = self.started()
            live = self.app.review_live()
            with self.db() as db:
                report = a.first_cards_report(db, self.app.config['accounts'])
            self.assertEqual(got['eta_minutes'], 2)
            self.assertEqual(got['eta_minutes'], live['first_eta'])
            self.assertEqual(got['eta_minutes'], report['eta_minutes'])
            with self.db() as db:
                note_model_check(db, {'model': 'openai/gpt-test', 'ok': True, 'at': a.now()})
            self.assertEqual(self.app.review_live()['first_eta'], 1)
            self.assertEqual(self.app.review_step(lambda req: {'status': 'admitted'}), 'admitted')
            self.assertEqual(self.started()['eta_minutes'], 1)
            self.assertEqual(self.app.review_live()['first_eta'], 1)
            with self.db() as db:
                self.assertEqual(a.first_cards_report(db, self.app.config['accounts'])['eta_minutes'], 1)
