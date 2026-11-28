"""Run detail kept for good (experience.py, keep_experience): Do it tool calls, run evidence, memory use and first-pass
verdicts outlive every clock while the flag is on, go by their old clocks with it off, keep Careful's 30 days, and the
owner's deletes still reach them. KEPT names each kept store with how to seed a row and how to count what is left: a
store added to experience.STORES must be added here, and every delete below is checked against all of them."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest

from pinned import pinned
import test_graph as tg

import experience
import machine.main as machine_main
from machine.store import first_pass
import retention
import security_levels
import work_removal

NOW = dt.datetime(2026, 11, 28, 3, 30, tzinfo=dt.timezone.utc)


def ago(days):
    return (NOW - dt.timedelta(days=days)).isoformat()


def todo(db, card, at, event_ids=(), accounts=('work',), title='Title', body='Body', status='completed'):
    db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,?,?)",
               (card, 'k-' + card, title, body, json.dumps(list(event_ids)), json.dumps(list(accounts)), status, at))


# store -> (seed(db, key, at, card, event, fact, text), left(db, key)): a row tied to a to-do, a message, a note and a text
def _seed_calls(db, key, at, card, event, fact, text):
    db.execute('INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at) VALUES(?,?,?,?,?,?)',
               ('job-' + key, card, 'job-' + key, 'ok', at, at))
    db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,'c1','browser',?,?)",
               ('job-' + key, json.dumps({'text': text}), at))


def _seed_evidence(db, key, at, card, event, fact, text):
    db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,finished_at,evidence,draft) VALUES(?,'ok',?,?,?,?,'{}')",
               ('run-' + key, at, at, at, json.dumps({'signals': [{'text': text}]})))


def _seed_memory(db, key, at, card, event, fact, text):
    db.executemany("INSERT INTO memory_use(at,purpose,run_id,suggestion_id,kind,row_id,how) VALUES(?,'ask',?,?,?,?,'search')",
                   [(at, 'run-' + key, card if kind == 'signal' else '', kind, row) for kind, row in (('signal', str(event)), ('fact', str(fact)))])


def _seed_first_pass(db, key, at, card, event, fact, text):
    first_pass.ensure(db)
    db.execute("INSERT INTO first_pass(event_id,version,verdict,what,by,at) VALUES(?,1,'skip','newsletter','rules',?)", (event, at))


KEPT = {
    'preparation_calls': (_seed_calls, lambda db, key: db.execute('SELECT count(*) FROM preparation_calls WHERE job_id=?', ('job-' + key,)).fetchone()[0]),
    'profile_runs.evidence': (_seed_evidence, lambda db, key: db.execute('SELECT count(*) FROM profile_runs WHERE run_id=? AND evidence IS NOT NULL',
                                                                         ('run-' + key,)).fetchone()[0]),
    'memory_use': (_seed_memory, lambda db, key: db.execute('SELECT count(*) FROM memory_use WHERE run_id=?', ('run-' + key,)).fetchone()[0]),
    'first_pass': (_seed_first_pass, lambda db, key: db.execute("SELECT count(*) FROM first_pass WHERE event_id=(SELECT id FROM events WHERE source_id=?)",
                                                                ('src-' + key,)).fetchone()[0]),
}


def seed(store, key, at, account='work', text='Nothing in particular', event_from='Pat Doe <pat@example.org>', status='completed'):
    """A message, a note and a to-do made from it, with one row of every kept store about them. Returns the to-do id."""
    store.commit_page(account, {}, [{'account_id': account, 'source_id': 'src-' + key, 'kind': 'gmail.message', 'occurred_at': at, 'title': 'Note ' + key,
                                     'body': 'Hello', 'deleted': False, 'metadata': {'from': event_from, 'to': 'sam@acme.com', 'message-id': f'<{key}@x>'}}])
    with store.connect() as db:
        event = db.execute('SELECT id FROM events WHERE source_id=?', ('src-' + key,)).fetchone()[0]
        todo(db, 'card-' + key, at, [event], [account], status=status)
        db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,'approve','','dashboard',?)",
                   ('d-' + key, 'card-' + key, at))
        fact = db.execute('INSERT INTO facts(text,decision_id,suggestion_id,created_at) VALUES(?,?,?,?)',
                          ('Prefers short notes ' + key, 'd-' + key, 'card-' + key, at)).lastrowid
        for name, (put, _) in KEPT.items():
            put(db, key, at, 'card-' + key, event, fact, text)
    return 'card-' + key


def left(store, key):
    with store.connect() as db:
        return {name: count(db, key) for name, (_, count) in KEPT.items()}


class Clocks(unittest.TestCase):
    """Day 91 with a pinned clock: everything stays with the flag on, goes with it off; Careful still cuts at 30 days."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path)
        clock = pinned(NOW)
        clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)

    def test_every_kept_store_is_in_the_table(self):
        self.assertEqual(set(KEPT), set(experience.STORES))

    def night(self, config):
        """The nightly pass and a review's first pass, as the service runs them."""
        self.store.config = config
        self.store.first_pass_keep([], {}, 'rules')
        return retention.run(self.store.connect, str(self.path), now=NOW, rotate=False, busy=0, config=config)

    def test_day_91_rows_stay_with_the_flag_on_and_go_with_it_off(self):
        seed(self.store, 'old', ago(91))
        seed(self.store, 'new', ago(1))
        report = self.night({})
        self.assertEqual((report['preparation_calls'], report['profile_evidence'], report['memory_use']), ('kept', 'kept', 'kept'))
        self.assertEqual(left(self.store, 'old'), {'preparation_calls': 1, 'profile_runs.evidence': 1, 'memory_use': 2, 'first_pass': 1})
        report = self.night({'keep_experience': True})
        self.assertEqual(left(self.store, 'old'), {'preparation_calls': 1, 'profile_runs.evidence': 1, 'memory_use': 2, 'first_pass': 1})
        report = self.night({'keep_experience': False})  # the old clocks: 90, 90, 60 and 30 days
        self.assertEqual((report['preparation_calls'], report['profile_evidence'], report['memory_use']), (1, 1, 2))
        self.assertEqual(left(self.store, 'old'), dict.fromkeys(KEPT, 0))
        self.assertEqual(left(self.store, 'new'), {'preparation_calls': 1, 'profile_runs.evidence': 1, 'memory_use': 2, 'first_pass': 1})

    def test_careful_still_cuts_at_30_days_with_the_flag_on(self):
        seed(self.store, 'month', ago(31))
        seed(self.store, 'fresh', ago(29))
        with self.store.connect() as db:
            security_levels.set_pref(db, 'keep_days', '30')
        self.night({})
        self.assertEqual(left(self.store, 'month'), dict.fromkeys(KEPT, 0))
        self.assertEqual(left(self.store, 'fresh'), {'preparation_calls': 1, 'profile_runs.evidence': 1, 'memory_use': 2, 'first_pass': 1})

    def test_the_days_each_setting_gives(self):
        with self.store.connect() as db:
            self.assertIsNone(experience.prune_days(db, {}, 90))
            self.assertEqual(experience.prune_days(db, {'keep_experience': False}, 60), 60)
            security_levels.set_pref(db, 'keep_days', '90')  # Standard picked again: still for good
            self.assertIsNone(experience.prune_days(db, {}, 30))
            security_levels.set_pref(db, 'keep_days', '30')
            self.assertEqual([experience.prune_days(db, config, 90) for config in ({}, {'keep_experience': False})], [30, 30])
            self.assertEqual(experience.prune_days(db, {}, 60), 30)


class DeletePermanently(unittest.TestCase):
    """Delete permanently leaves nothing about the person in any kept store; what is about others stays."""
    add, build, ids = tg.Graph.add, tg.Graph.build, tg.Graph.ids

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = tg.CONFIG
        self.app.graph_later = lambda: None

    def test_nothing_about_them_is_left_in_a_kept_store(self):
        lee = tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Quote')
        self.add(lee)
        self.build()
        at = tg.NOW.isoformat()
        seed(self.store, 'their', at, event_from='Lee Parker <lee@globex.com>', text='Wrote to lee@globex.com')  # their message
        seed(self.store, 'named', at, text='Lee Parker asked for the quote')  # names them in full
        seed(self.store, 'other', at, text='Ann asked for the quote')  # about someone else: stays
        with self.store.connect() as db:
            lee_id = self.ids([lee['source_id']])[0]
            todo(db, 'card-about', at, [lee_id], title='Reply to Lee', status='pending')  # a to-do about them: "Hi Lee" goes too
            _seed_calls(db, 'about', at, 'card-about', lee_id, 0, 'Hi Lee, the quote is attached')
            _seed_calls(db, 'about-other', at, 'card-other', 0, 0, 'Hi Lee from another team')  # a first name on another to-do: stays
            about = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Prefers calls in the morning','d-lee',?)", (at,)).lastrowid
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (about, 'email:lee@globex.com', at))
            _seed_memory(db, 'lee', at, '', lee_id, about, '')
            _seed_first_pass(db, 'lee', at, '', lee_id, about, '')
        self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        # their message went with its verdict and the line that read it; the note made on that to-do stays, and its line
        self.assertEqual(left(self.store, 'their'), {'preparation_calls': 0, 'profile_runs.evidence': 0, 'memory_use': 1, 'first_pass': 0})
        self.assertEqual(left(self.store, 'named'), {'preparation_calls': 0, 'profile_runs.evidence': 0, 'memory_use': 2, 'first_pass': 1})
        self.assertEqual(left(self.store, 'other'), {'preparation_calls': 1, 'profile_runs.evidence': 1, 'memory_use': 2, 'first_pass': 1})
        with self.store.connect() as db:
            self.assertEqual(KEPT['preparation_calls'][1](db, 'about'), 0)
            self.assertEqual(KEPT['preparation_calls'][1](db, 'about-other'), 1)
            self.assertEqual(KEPT['memory_use'][1](db, 'lee'), 0)
            self.assertEqual(db.execute('SELECT count(*) FROM first_pass WHERE event_id=?', (lee_id,)).fetchone()[0], 0)
            for table, column in (('preparation_calls', 'params'), ('profile_runs', 'evidence')):
                texts = ' '.join(str(r[0]) for r in db.execute(f'SELECT {column} FROM {table}'))
                for needle in ('lee@globex.com', 'Lee Parker'):
                    self.assertNotIn(needle, texts, f'{needle} still in {table}')


class WorkFleetRemoval(unittest.TestCase):
    """Leaving a Work Fleet leaves nothing of the company in any kept store; personal rows stay, evidence of ended runs goes."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path)
        self.config = {'database': str(self.path), 'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'sam@acme.com'},
                                                                {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example'}]}

    def test_nothing_of_the_company_is_left_in_a_kept_store(self):
        seed(self.store, 'work', NOW.isoformat(), account='work', text='A work page')
        seed(self.store, 'home', NOW.isoformat(), account='home', text='A personal page')
        with self.store.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence) VALUES('going','running',?,?,'read now')", (NOW.isoformat(),) * 2)
        work_removal.purge(self.config, ['work'], self.store)
        self.assertEqual(left(self.store, 'work'), dict.fromkeys(KEPT, 0))
        self.assertEqual(left(self.store, 'home'), {'preparation_calls': 1, 'profile_runs.evidence': 0, 'memory_use': 2, 'first_pass': 1})
        with self.store.connect() as db:  # a run still going keeps what it reads
            self.assertEqual(db.execute("SELECT evidence FROM profile_runs WHERE run_id='going'").fetchone()[0], 'read now')


class Exclusion(unittest.TestCase):
    def test_an_excluded_message_leaves_no_verdict_or_memory_line(self):
        with tempfile.TemporaryDirectory() as temp:
            store = machine_main.Store(Path(temp) / 'events.sqlite')
            seed(store, 'out', NOW.isoformat())
            seed(store, 'stays', NOW.isoformat())
            with store.connect() as db:
                store.exclude_sources(db, 'work', ['src-out'], reason='owner_exclude_rule')
            out = left(store, 'out')
            self.assertEqual((out['first_pass'], out['memory_use']), (0, 1))  # the note's line stays: the note does
            self.assertEqual(left(store, 'stays'), {'preparation_calls': 1, 'profile_runs.evidence': 1, 'memory_use': 2, 'first_pass': 1})


if __name__ == '__main__':
    unittest.main()
