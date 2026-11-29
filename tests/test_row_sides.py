"""Work or Personal on the row (machine/store/row_sides.py): a signal, a fact and a proposal keep the side they had
when they were written, so removing or relabeling an account later moves nothing after the fact. Rows from before
are filled in once from config.json and say inferred. The older learning-loop facts get where they would hold from
their pass's evidence page, in a column of its own. Nothing reads the new columns yet. Temporary stores with made-up
data."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
import retention
import test_graph as tg
from machine.store import facts, proposals, row_sides
from pinned import pinned

NOW = '2026-11-10T10:00:00+00:00'
ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'boundary': 'work:acme'},
            {'id': 'home', 'service': 'gmail', 'boundary': 'personal:home'},
            {'id': 'side', 'service': 'gmail', 'boundary': 'work:acme', 'scope': 'personal'}]


def mail(source_id, account='work', text='Could you send the pricing?'):
    return {'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': NOW, 'title': 'Pricing', 'body': text,
            'deleted': False, 'metadata': {'from': 'Sam <sam@example.com>', 'thread_id': 't-' + source_id, 'labels': ['INBOX']}}


class Case(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        clock = pinned(NOW)
        self.pin = clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.accounts = [dict(a) for a in ACCOUNTS]

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute(sql, args)]

    def sides(self):
        return {r['source_id']: (r['side'], r['side_by']) for r in self.rows('SELECT source_id,side,side_by FROM events')}

    def backfill(self, accounts=None):
        return row_sides.backfill(self.store.connect, accounts if accounts is not None else self.store.accounts)


class Stamped(Case):
    def test_each_signal_keeps_the_side_its_account_had_when_written(self):
        self.store.commit_page('work', {}, [mail('w1')])
        self.store.commit_page('home', {}, [mail('h1', 'home')])
        self.store.commit_page('side', {}, [mail('s1', 'side')])
        self.assertEqual(self.sides(), {'w1': ('work', 'written'), 'h1': ('personal', 'written'), 's1': ('personal', 'written')})

    def test_removing_an_account_from_config_leaves_its_signals_saying_work(self):
        self.store.commit_page('work', {}, [mail('w1'), mail('w2')])
        self.store.accounts = [a for a in ACCOUNTS if a['id'] != 'work']  # the account is taken out of config.json
        self.store.commit_page('home', {}, [mail('h1', 'home')])
        report = self.backfill()
        self.assertEqual(report['events'], 0)  # nothing without a stamp: the old signals are not inferred again
        self.assertEqual(self.sides()['w1'], ('work', 'written'))
        self.assertEqual(self.sides()['w2'], ('work', 'written'))
        self.store.accounts = [{**a, 'scope': 'personal'} if a['id'] == 'home' else a for a in ACCOUNTS]  # relabeled
        self.assertEqual(self.backfill()['events'], 0)
        self.assertEqual(self.sides()['h1'], ('personal', 'written'))

    def test_a_store_that_knows_no_accounts_stamps_nothing(self):
        self.store.accounts = []
        self.store.commit_page('work', {}, [mail('w1')])
        self.assertEqual(self.sides(), {'w1': (None, None)})
        self.assertEqual(self.backfill([]), {'skipped': 'no accounts'})

    def test_a_fact_keeps_its_own_area_or_its_to_dos(self):
        self.store.commit_page('home', {}, [mail('h1', 'home')])
        sid = self.store.suggest('task', 'Send Sam the pricing', 'Sam asked for the pricing.', [1])['id']
        with self.store.connect() as db:  # a connected AI's fact, with its area
            facts.save_learned(db, 'Sam likes short replies', 'fact', 'fact', None, 'ai:c1', 'ai:Claude', 'work')
        with self.store.connect() as db:  # one from nothing placed, and one with a to-do and no area of its own
            row_sides.fact(db, db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Sam is away in May','d:y',?,'fact')", (NOW,)).lastrowid)
            fact_id = db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES('Sam pays late','d:z',?,?,'fact')",
                                 (sid, NOW)).lastrowid
            row_sides.fact(db, fact_id)
        got = {r['text']: (r['written_side'], r['side_by']) for r in self.rows('SELECT text,written_side,side_by FROM facts')}
        self.assertEqual(got['Sam likes short replies'], ('work', 'written'))
        self.assertEqual(got['Sam is away in May'], (None, 'written'))  # from nothing placed
        self.assertEqual(got['Sam pays late'], ('personal', 'written'))  # its to-do came in on a personal account

    def test_a_proposal_keeps_its_to_dos_side_and_one_not_made_its_messages(self):
        self.store.commit_page('work', {}, [mail('w1')])
        self.store.commit_page('home', {}, [mail('h1', 'home')])
        sid = self.store.suggest('task', 'Send Sam the pricing', 'Sam asked for the pricing.', [1])['id']
        with self.store.connect() as db:
            proposals.refused(db, {'title': 'Call Sam', 'body': 'x', 'event_ids': [2]}, ValueError('no number'))
        got = {(r['suggestion_id'] is not None): (r['side'], r['side_by']) for r in self.rows('SELECT suggestion_id,side,side_by FROM proposal_revisions')}
        self.assertEqual(got, {True: ('work', 'written'), False: ('personal', 'written')})
        self.assertTrue(sid)


class Backfilled(Case):
    def test_a_backfilled_row_says_inferred(self):
        self.store.accounts = []  # written before stamps: nothing on the row
        self.store.commit_page('work', {}, [mail('w1')])
        self.store.commit_page('home', {}, [mail('h1', 'home')])
        sid = self.store.suggest('task', 'Send Sam the pricing', 'Sam asked for the pricing.', [1])['id']
        with self.store.connect() as db:  # an older release wrote it: no stamp
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind,side) VALUES('Sam likes short replies','ai:c1',?,'fact','personal')", (NOW,))
        self.assertEqual(self.sides(), {'w1': (None, None), 'h1': (None, None)})
        report = self.backfill(ACCOUNTS)
        self.assertEqual((report['events'], report['facts'], report['proposals']), (2, 1, 1))
        self.assertEqual(self.sides(), {'w1': ('work', 'inferred'), 'h1': ('personal', 'inferred')})
        self.assertEqual(self.rows('SELECT written_side,side_by FROM facts'), [{'written_side': 'personal', 'side_by': 'inferred'}])
        self.assertEqual(self.rows('SELECT side,side_by FROM proposal_revisions WHERE suggestion_id=?', sid), [{'side': 'work', 'side_by': 'inferred'}])
        again = self.backfill(ACCOUNTS)  # done once per row
        self.assertEqual((again['events'], again['facts'], again['proposals']), (0, 0, 0))

    def test_an_account_no_longer_in_config_is_inferred_as_unknown(self):
        self.store.accounts = []
        self.store.commit_page('gone', {}, [mail('g1', 'gone')])
        self.backfill(ACCOUNTS)
        self.assertEqual(self.sides(), {'g1': (None, 'inferred')})

    def test_the_nightly_retention_runs_it_in_batches(self):
        self.store.accounts = []
        self.store.commit_page('work', {}, [mail(f'w{n}') for n in range(5)])
        old = row_sides.BATCH
        row_sides.BATCH = 2
        self.addCleanup(setattr, row_sides, 'BATCH', old)
        report = retention.run(self.store.connect, self.store.path, rotate=False, config={'accounts': ACCOUNTS})
        self.assertEqual(report['row_sides']['events'], 5)
        self.assertEqual(set(self.sides().values()), {('work', 'inferred')})


class LoopScopes(Case):
    """A fact the learning loop wrote before it said where facts hold: where it would hold, from its pass's page."""

    def page(self, run_id, keys, changes, signals=None):
        with self.store.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,kind,status,started_at,updated_at,draft,evidence) VALUES(?,'tune','ok',?,?,?,?)",
                       (run_id, NOW, NOW, json.dumps({'changes': changes}), json.dumps({'keys': keys, 'signals': signals or []})))

    def loop_fact(self, text, run_id):
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES(?,?,?,'fact')", (text, 'tune:' + run_id, NOW))

    def decided(self, account, source):
        self.store.commit_page(account, {}, [mail(source, account)])
        event = self.rows('SELECT id FROM events WHERE source_id=?', source)[0]['id']
        sid = self.store.suggest('task-' + source, 'Send the pricing', 'They asked.', [event])['id']
        self.store.decide(sid, 'reject', '', 'click-' + source, 'dashboard')
        return self.rows('SELECT id FROM decisions WHERE suggestion_id=?', sid)[0]['id']

    def test_older_loop_facts_get_an_inferred_scope_and_scope_stays(self):
        one, two = self.decided('work', 'w1'), self.decided('work', 'w2')
        mixed = self.decided('home', 'h1')
        self.page('r1', [['decision', one, NOW], ['decision', two, NOW]], [{'kind': 'fact', 'text': 'Pricing  goes out on Mondays'}])
        self.page('r2', [['decision', one, NOW], ['decision', mixed, NOW]], [{'kind': 'fact', 'text': 'Quotes are in euros'}])
        self.loop_fact('Pricing goes out on Mondays', 'r1')
        self.loop_fact('Quotes are in euros', 'r2')
        self.loop_fact('No page left for this one', 'r3')
        report = self.backfill()
        self.assertEqual(report['loop_scopes'], 2)
        got = {r['text']: (r['scope'], r['scope_inferred']) for r in self.rows('SELECT text,scope,scope_inferred FROM facts')}
        self.assertEqual(got['Pricing goes out on Mondays'], (None, 'area:work'))
        self.assertEqual(got['Quotes are in euros'], (None, row_sides.UNPLACED))  # its signals share nothing
        self.assertEqual(got['No page left for this one'], (None, None))  # nothing made up
        with self.store.connect() as db:  # once: a later night leaves it
            db.execute("UPDATE facts SET scope_inferred=NULL WHERE text='Quotes are in euros'")
        self.assertEqual(self.backfill()['loop_scopes'], 0)

    def test_forget_takes_an_inferred_scope_that_names_a_person(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind,scope_inferred) VALUES('Lee wants PDFs','tune:x',?,'fact','with:email:lee@globex.com')", (NOW,))
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind,scope_inferred) VALUES('Ann wants calls','tune:x',?,'fact','with:email:ann@hooli.example')", (NOW,))
            row_sides.forget(db, ['email:lee@globex.com'])
        self.assertEqual({r['text']: r['scope_inferred'] for r in self.rows('SELECT text,scope_inferred FROM facts')},
                         {'Lee wants PDFs': None, 'Ann wants calls': 'with:email:ann@hooli.example'})


class Deletion(unittest.TestCase):
    """Delete permanently reaches the inferred scope; the stamps go with their rows."""

    def test_delete_permanently_leaves_no_inferred_scope_naming_them(self):
        tg.Graph.setUp(self)
        lee = tg.mail(3, 'Lee Park <lee@globex.com>', 'sam@acme.com', title='Quote')
        tg.Graph.add(self, lee)
        tg.Graph.build(self)
        with self.store.connect() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind,scope_inferred) VALUES('Wants PDFs','tune:x',?,'fact','with:email:lee@globex.com')", (NOW,))
        self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        with self.store.connect() as db:
            self.assertFalse(db.execute("SELECT 1 FROM facts WHERE scope_inferred LIKE '%lee@globex.com%'").fetchone())
            self.assertFalse(db.execute("SELECT 1 FROM events WHERE side IS NOT NULL AND source_id=?", (lee['source_id'],)).fetchone())


if __name__ == '__main__':
    unittest.main()
