"""Run detail kept for good (machine/runs/experience.py, keep_experience): Do it tool calls, run evidence, memory use, first-pass
verdicts and The Machine's own record of a run (its turns and inputs, machine/runs/run_record.py) outlive every clock while the
flag is on, go by their old clocks with it off, the same at Careful, and the
owner's deletes still reach them. KEPT names each kept store with how to seed a row and how to count what is left: a
store added to experience.STORES must be added here, and every delete below is checked against all of them."""
import collections
import datetime as dt
import json
from pathlib import Path
import random
import tempfile
import unittest

from pinned import pinned
import test_graph as tg

from machine.runs import experience
from machine.graph import core as graph
import machine.main as machine_main
from machine.store import action_outcomes, core, first_pass
import retention
from machine.runs import run_record
from machine.store import runtime_items
from machine import security_levels
from machine import work_removal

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


def _seed_outcome(db, key, at, card, event, fact, text):
    action_outcomes.write(db, 'out-' + key, 'todo', card, 'done', 'model:handled_check', 'likely', [('event', event, 1)], at=at, note=text, suggestion_id=card)


# what reaches the message: the outcome's link to it (records like decisions and the proposal log, no clock: kept with
# keep_experience off and at Careful too)
def _left_outcome(db, key):
    return db.execute("SELECT count(*) FROM outcome_links WHERE outcome_id=? AND kind='event'", ('out-' + key,)).fetchone()[0]


def _seed_effect(db, key, at, card, event, fact, text):
    db.execute("INSERT INTO action_effects(job_id,suggestion_id,at,kind,effect_key,anchor_kind,anchor_id,provider_id) VALUES(?,?,?,'whatsapp','k','event',?,'m1')",
               ('job-' + key, card, at, str(event)))


# what an action did, anchored at the message it answered: the anchor reaches the message, the row the to-do (no clock)
def _left_effect(db, key):
    return db.execute('SELECT count(*) FROM action_effects WHERE job_id=? AND anchor_id IS NOT NULL', ('job-' + key,)).fetchone()[0]


def _seed_turns(db, key, at, card, event, fact, text):
    run_record.open_run(db, 'job-' + key, 'preparation', at, suggestion_id=card)
    run_record.open_attempt(db, 'job-' + key, at)
    run_record.add_turn(db, 'job-' + key, 'start', text, at, 'start', 'service', suggestion_id=card)


def _seed_inputs(db, key, at, card, event, fact, text):
    run_record.add_input(db, 'job-' + key, 'todo', card, at, suggestion_id=card)
    run_record.add_input(db, 'job-' + key, 'event', event, at, 1, 'todo', event, card)


KEPT = {
    'preparation_calls': (_seed_calls, lambda db, key: db.execute('SELECT count(*) FROM preparation_calls WHERE job_id=?', ('job-' + key,)).fetchone()[0]),
    'profile_runs.evidence': (_seed_evidence, lambda db, key: db.execute('SELECT count(*) FROM profile_runs WHERE run_id=? AND evidence IS NOT NULL',
                                                                         ('run-' + key,)).fetchone()[0]),
    'memory_use': (_seed_memory, lambda db, key: db.execute('SELECT count(*) FROM memory_use WHERE run_id=?', ('run-' + key,)).fetchone()[0]),
    'first_pass': (_seed_first_pass, lambda db, key: db.execute("SELECT count(*) FROM first_pass WHERE event_id=(SELECT id FROM events WHERE source_id=?)",
                                                                ('src-' + key,)).fetchone()[0]),
    'outcomes': (_seed_outcome, _left_outcome),
    'action_effects': (_seed_effect, _left_effect),
    'run_turns': (_seed_turns, lambda db, key: db.execute('SELECT count(*) FROM run_turns WHERE run_id=? AND text IS NOT NULL', ('job-' + key,)).fetchone()[0]),
    'run_inputs': (_seed_inputs, lambda db, key: db.execute('SELECT count(*) FROM run_inputs WHERE run_id=?', ('job-' + key,)).fetchone()[0]),
}
ALL = {'preparation_calls': 1, 'profile_runs.evidence': 1, 'memory_use': 2, 'first_pass': 1, 'outcomes': 1, 'action_effects': 1, 'run_turns': 1,
       'run_inputs': 2}  # one seed, untouched
RECORDS = {'outcomes': 1, 'action_effects': 1}  # records: no clock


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
    """Day 91 with a pinned clock: everything stays with the flag on, goes with it off; Careful keeps it the same."""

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
        self.assertEqual((report['preparation_calls'], report['profile_evidence'], report['memory_use'], report['run_record']), ('kept',) * 4)
        self.assertEqual(left(self.store, 'old'), ALL)
        report = self.night({'keep_experience': True})
        self.assertEqual(left(self.store, 'old'), ALL)
        report = self.night({'keep_experience': False})  # the old clocks: 90, 90, 60 and 30 days
        self.assertEqual((report['preparation_calls'], report['profile_evidence'], report['memory_use'], report['run_record']), (1, 1, 2, 5))  # run, attempt, turn, 2 inputs
        self.assertEqual(left(self.store, 'old'), {**dict.fromkeys(KEPT, 0), **RECORDS})
        self.assertEqual(left(self.store, 'new'), ALL)

    def careful(self):
        """The Careful level, also with the 30 days it stored before every level kept history the same."""
        with self.store.connect() as db:
            security_levels.apply(db, 'careful')
            db.execute(security_levels.SCHEMA)
            db.execute("INSERT OR REPLACE INTO security_prefs(key,value) VALUES('keep_days','30')")
            self.assertEqual(security_levels.label(db), 'careful')

    def test_careful_keeps_every_store_as_standard_does(self):
        seed(self.store, 'month', ago(31))
        seed(self.store, 'old', ago(91))
        self.careful()
        report = self.night({})
        self.assertEqual((report['preparation_calls'], report['profile_evidence'], report['memory_use'], report['run_record']), ('kept',) * 4)
        for key in ('month', 'old'):  # content and the content-free record alike
            self.assertEqual(left(self.store, key), ALL, key)
        self.night({'keep_experience': False})  # the owner's own choice: the old clocks, the same as at Standard
        self.assertEqual(left(self.store, 'old'), {**dict.fromkeys(KEPT, 0), **RECORDS})
        self.assertEqual(left(self.store, 'month'), dict(ALL, first_pass=0))

    def test_the_days_each_setting_gives(self):
        with self.store.connect() as db:
            self.assertIsNone(experience.prune_days(db, {}, 90))
            self.assertEqual(experience.prune_days(db, {'keep_experience': False}, 60), 60)
        self.careful()
        with self.store.connect() as db:  # the same at Careful
            self.assertIsNone(experience.prune_days(db, {}, 30))
            self.assertEqual([experience.prune_days(db, {'keep_experience': False}, d) for d in (90, 60, 30)], [90, 60, 30])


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
            _seed_turns(db, 'about', at, 'card-about', lee_id, 0, 'Hi Lee, the quote is attached')
            _seed_calls(db, 'about-other', at, 'card-other', 0, 0, 'Hi Lee from another team')  # a first name on another to-do: stays
            for job, text in (('s-named', json.dumps({'from': 'Lee Parker'})), ('job-about', 'Hi Lee, the quote'), ('s-first', 'Hi Lee from another team')):
                session(db, job, at, text)  # our own engine's sessions: named in full, on a to-do about them, a first name elsewhere
            about = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Prefers calls in the morning','d-lee',?)", (at,)).lastrowid
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (about, 'email:lee@globex.com', at))
            _seed_memory(db, 'lee', at, '', lee_id, about, '')
            _seed_first_pass(db, 'lee', at, '', lee_id, about, '')
        self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        # their message went with its verdict and the line that read it; the note made on that to-do stays, and its line
        self.assertEqual(left(self.store, 'their'), {'preparation_calls': 0, 'profile_runs.evidence': 0, 'memory_use': 1, 'first_pass': 0, 'outcomes': 0, 'action_effects': 0,
                                                     'run_turns': 0, 'run_inputs': 1})
        self.assertEqual(left(self.store, 'named'), {'preparation_calls': 0, 'profile_runs.evidence': 0, 'memory_use': 2, 'first_pass': 1, 'outcomes': 1,
                                                     'action_effects': 1, 'run_turns': 0, 'run_inputs': 2})
        self.assertEqual(left(self.store, 'other'), ALL)
        with self.store.connect() as db:
            self.assertEqual(KEPT['preparation_calls'][1](db, 'about'), 0)
            self.assertEqual(KEPT['run_turns'][1](db, 'about'), 0)
            self.assertEqual(db.execute("SELECT gap FROM run_turns WHERE run_id='job-about'").fetchone()[0], 'redacted')  # the turn says what happened to it
            self.assertEqual(KEPT['preparation_calls'][1](db, 'about-other'), 1)
            self.assertEqual(KEPT['memory_use'][1](db, 'lee'), 0)
            self.assertEqual({r[0] for r in db.execute('SELECT session FROM runtime_items')}, {'s-first'})
            self.assertEqual(db.execute('SELECT count(*) FROM first_pass WHERE event_id=?', (lee_id,)).fetchone()[0], 0)
            for table, column in (('preparation_calls', 'params'), ('profile_runs', 'evidence'), ('run_turns', 'text')):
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
        # from before the company's first message: a page it read can't hold one (later ones go: Every delete below)
        seed(self.store, 'home', ago(1), account='home', text='A personal page')
        with self.store.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence) VALUES('going','running',?,?,'read now')", (NOW.isoformat(),) * 2)
        work_removal.purge(self.config, ['work'], self.store)
        self.assertEqual(left(self.store, 'work'), dict.fromkeys(KEPT, 0))
        self.assertEqual(left(self.store, 'home'), {**ALL, 'profile_runs.evidence': 0})
        with self.store.connect() as db:  # a run still going keeps what it reads
            self.assertEqual(db.execute("SELECT evidence FROM profile_runs WHERE run_id='going'").fetchone()[0], 'read now')


LEE = 'Lee Parker <lee@globex.com>'


SUBJECT = 'Quote for the spring office move'
BODY = ('Thanks for the call today. Here is the quote for moving the office in spring, with the van and two movers '
        'included, and the boxes delivered a week before.\n> On Monday you wrote: can you send a quote?\nKind regards, Lee')
# A browser page that shows the message, with nothing in it that names it
PAGE = json.dumps({'snapshot': 'Inbox\n- heading "' + SUBJECT.upper() + '"\n- text "Thanks for the call today.  Here is the QUOTE for moving '
                                'the office in spring, with the van"'})


def message(source_id, account, sender, days, thread, title='Quote', body='Hello'):
    return {'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': tg.at(days), 'title': title, 'body': body,
            'deleted': False, 'metadata': {'from': sender, 'to': 'sam@acme.com', 'labels': ['INBOX'], 'thread_id': thread,
                                           'message-id': f'<{source_id}@mail.example>'}}


def names(event, note=0):  # a list of messages as a tool shows them (review_view); a note's id is no message's
    return json.dumps({'events': [{'id': event, 'account_id': 'work', 'kind': 'gmail.message', 'title': 'Quote'}], 'facts': [{'id': note, 'kind': 'fact'}]})


def own(*events):  # the owner's messages as a profile run reads them (own_messages)
    return json.dumps({'messages': [{'id': e, 'source': 'email', 'account': 'work', 'text': 'Thanks'} for e in events]})


def session(db, job, at, text):
    """A to-do's session as our own engine keeps it: its start, a tool's answer with this text, a reply."""
    db.executemany('INSERT INTO runtime_items(session,run_id,item,at) VALUES(?,?,?,?)', [(job, job, json.dumps(item), at) for item in (
        {'role': 'user', 'content': 'Prepare the to-do as the brief says'}, {'type': 'function_call_output', 'call_id': 'c1', 'output': text},
        {'type': 'message', 'role': 'assistant', 'content': [{'type': 'output_text', 'text': 'Done.'}]})])


# Every owner delete against every kept store: (store, how the row is tied) -> what is left after an exclusion, a Work
# Fleet removal and Delete permanently of the message's sender. The message came in 2 days ago; rows started 1 day ago
# unless "before" (10 days ago). Rows of the other message (a personal account, another person) must stay.
EVERY = {
    ('preparation_calls', 'todo'): (0, 0, 0),       # a Do it job of a to-do made from it
    ('preparation_calls', 'read'): (0, 0, 0),       # a job whose prompt read it (memory_use), naming the other message
    ('preparation_calls', 'id'): (0, 0, 0),         # a result that lists it by event id
    ('preparation_calls', 'source'): (0, 0, 0),     # a command with its Gmail id
    ('preparation_calls', 'thread'): (0, 0, 0),     # a page of its thread
    ('preparation_calls', 'page'): (0, 0, 0),       # no link, but a page that shows its subject and text
    ('preparation_calls', 'subject'): (0, 0, 0),    # no link, its subject in a command's output
    ('preparation_calls', 'other'): (1, 1, 1),      # names the other message only
    ('preparation_calls', 'unrelated'): (1, 1, 1),  # no link and none of its text: a page about something else
    ('preparation_calls', 'before'): (1, 1, 1),     # from before it came in
    ('profile_runs.evidence', 'read'): (0, 0, 0),   # a run whose prompt read it
    ('profile_runs.evidence', 'id'): (0, 0, 0),     # the owner's messages, it among them
    ('profile_runs.evidence', 'quoted'): (0, 0, 0),  # a note that quotes its body
    ('profile_runs.evidence', 'other'): (1, 0, 1),  # Work Fleet removal clears every run that ended
    ('profile_runs.evidence', 'unrelated'): (1, 0, 1),
    ('profile_runs.evidence', 'before'): (1, 0, 1),
    ('profile_runs.evidence', 'going'): (1, 1, 1),  # a run still going keeps what it reads
    ('memory_use', 'gone'): (0, 0, 0),
    ('memory_use', 'other'): (1, 1, 1),
    ('first_pass', 'gone'): (0, 0, 0),
    ('first_pass', 'other'): (1, 1, 1),
    ('run_turns', 'given'): (0, 0, 0),              # the start of a run that was given it: its text goes
    ('run_turns', 'read'): (0, 0, 0),               # the start of a run whose prompt read it (memory_use)
    ('run_turns', 'other'): (1, 1, 1),              # given the other message only
    ('run_inputs', 'gone'): (0, 0, 0),              # the row that links a run to it
    ('run_inputs', 'other'): (1, 1, 1),
    # Permanent ids (entity_ids on): the sender's entity, and their id on a note about them that is no company's. An
    # exclusion takes a message, not who wrote it; the others take the person and clear their id where it stays.
    ('entities', 'gone'): (1, 0, 0),
    ('entities', 'other'): (1, 1, 1),
    ('entity_id', 'gone'): (1, 0, 0),
    ('entity_id', 'other'): (1, 1, 1),
    ('outcomes', 'gone'): (0, 0, 0),   # an outcome's link to it, and the note that outcome had
    ('outcomes', 'other'): (1, 1, 1),
    ('action_effects', 'gone'): (0, 0, 0),  # an action's anchor at it (the row stays: its to-do is no company's)
    ('action_effects', 'other'): (1, 1, 1),
}
# Our own engine's working copy of a to-do's session (machine/store/runtime_items.py): kept for good by no setting, so in
# no STORES; the same deletes reach it, each session whole (every one below also has an item about nothing of the kind)
SESSIONS = {
    ('runtime_items', 'todo'): (0, 0, 0),       # the session of a to-do made from it
    ('runtime_items', 'read'): (0, 0, 0),       # of a run whose prompt read it (memory_use)
    ('runtime_items', 'given'): (0, 0, 0),      # of a run whose start was given it (run_inputs)
    ('runtime_items', 'id'): (0, 0, 0),         # a tool's answer lists it by event id
    ('runtime_items', 'page'): (0, 0, 0),       # a tool's answer shows its text
    ('runtime_items', 'other'): (1, 1, 1),      # names the other message only
    ('runtime_items', 'unrelated'): (1, 1, 1),
}
EVERY.update(SESSIONS)
ENTITY_STORES = ('entities', 'entity_id')
DELETES = ('exclusion', 'work_fleet_removal', 'delete_permanently')
# Its source deleting it (commit_page) reaches every store as an exclusion does: deletion wins over keeping
LIKE = {'deleted_at_source': 'exclusion'}


class EveryDelete(unittest.TestCase):
    """Each owner delete reaches every kept store by every tie to what it deletes, and nothing else."""
    add = tg.Graph.add
    CONFIG = {**tg.CONFIG, 'entity_ids': True}

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = self.CONFIG
        self.app.graph_later = lambda: None

    def build(self):
        with self.store.connect() as db:
            db.isolation_level = None
            return graph.build(db, {**self.CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}, tg.NOW.isoformat())

    def test_the_table_covers_every_kept_store(self):
        self.assertEqual({store for store, _ in EVERY}, set(experience.STORES) | set(ENTITY_STORES) | {'runtime_items'})

    def fill(self):
        self.add(message('msg-gone-000001', 'work', LEE, 2, 'thread-gone-0001', SUBJECT, BODY),
                 message('msg-other-00001', 'home', 'Ann Bell <ann@home.example>', 2, 'thread-other-001'))
        with self.store.connect() as db:  # a note about each sender, made from no to-do
            for n, about in enumerate(('email:lee@globex.com', 'email:ann@home.example'), 1):
                db.execute("INSERT INTO facts(id,text,decision_id,created_at) VALUES(?,'Prefers calls','d-none',?)", (n, tg.at(1)))
                db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'owner',?)", (n, about, tg.at(1)))
        self.build()
        with self.store.connect() as db:
            self.entity = {tie: db.execute('SELECT entity_id FROM entity_identifiers WHERE identifier=?', (about,)).fetchone()[0]
                           for tie, about in (('gone', 'email:lee@globex.com'), ('other', 'email:ann@home.example'))}
        gone, other = tg.Graph.ids(self, ['msg-gone-000001', 'msg-other-00001'])
        after, before = tg.at(1), tg.at(10)
        call = lambda db, tie, text, at=after: db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,'c1','exec',?,?,?)",
                                                          ('job-' + tie, json.dumps({'command': 'read'}), text, at))
        run = lambda db, tie, evidence, at=after, status='ok': db.execute(
            "INSERT INTO profile_runs(run_id,status,started_at,updated_at,finished_at,evidence,draft) VALUES(?,?,?,?,?,?,'{}')",
            ('run-' + tie, status, at, at, None if status == 'running' else at, evidence))
        with self.store.connect() as db:
            todo(db, 'card-todo', after, [gone], ['work'])
            _seed_calls(db, 'todo', after, 'card-todo', gone, 0, 'Nothing in particular')
            call(db, 'read', names(other))
            call(db, 'id', names(gone))
            call(db, 'source', 'Fetched msg-gone-000001')
            call(db, 'thread', 'https://mail.example/#thread-gone-0001')
            call(db, 'other', names(other, note=gone))  # a note with the same number as the message: not it
            call(db, 'page', PAGE)
            call(db, 'subject', 'Subject: RE: ' + SUBJECT)
            call(db, 'unrelated', json.dumps({'snapshot': 'Booking\n- text "Thanks for the call today. Your table for two is booked."'}))
            call(db, 'before', 'A page about the quote', before)
            run(db, 'read', own(other))
            run(db, 'id', own(gone, other))
            run(db, 'quoted', json.dumps({'learnings': True, 'rows': [{'what': 'note', 'note': 'Liked: "' + BODY[26:140] + '"'}]}))
            run(db, 'other', own(other))
            run(db, 'unrelated', json.dumps({'learnings': True, 'rows': [{'what': 'note', 'note': 'Shorter replies'}]}))
            run(db, 'before', json.dumps({'learnings': True, 'rows': [{'what': 'note', 'note': 'Shorter replies'}]}), before)
            run(db, 'going', 'reading now', after, 'running')
            db.executemany("INSERT INTO memory_use(at,purpose,run_id,suggestion_id,kind,row_id,how) VALUES(?,?,?,'','signal',?,'search')",
                           [(after, 'preparation', 'job-read', str(gone)), (after, 'tune', 'run-read', str(gone)), (after, 'ask', 'run-other', str(other))])
            for tie, text in (('todo', 'Nothing in particular'), ('read', names(other)), ('id', names(gone)), ('page', PAGE), ('other', names(other, note=gone)),
                              ('unrelated', json.dumps({'snapshot': 'Your table for two is booked.'}))):
                session(db, 'job-' + tie, after, text)
            session(db, 'run-given', after, 'Nothing in particular')
            first_pass.ensure(db)
            db.executemany("INSERT INTO first_pass(event_id,version,verdict,what,by,at) VALUES(?,1,'skip','newsletter','rules',?)", [(gone, after), (other, after)])
            for tie, event in (('gone', gone), ('other', other)):  # a to-do of neither: only the message's own delete reaches it
                action_outcomes.write(db, 'out-' + tie, 'todo', 'card-none', 'done', 'model:handled_check', 'likely', [('event', event, 1)], at=after,
                                      note='It was answered')
                _seed_effect(db, tie, after, 'card-none', event, 0, '')
            for run, event in (('run-given', gone), ('job-read', None), ('run-kept', other)):
                run_record.open_run(db, run, 'preparation', after)
                run_record.add_turn(db, run, 'start', 'Prepare the to-do as the brief says', after, 'start', 'service')
                if event:
                    run_record.add_input(db, run, 'event', event, after, 1, 'todo', event)
        return gone, other

    def delete(self, which):
        if which == 'exclusion':
            with self.store.connect() as db:
                self.store.exclude_sources(db, 'work', ['msg-gone-000001'], reason='owner_exclude_rule')
        elif which == 'work_fleet_removal':
            config = {'database': str(self.store.path), 'entity_ids': True, 'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'sam@acme.com'},
                                                                     {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example'}]}
            work_removal.purge(config, ['work'], self.store)
        elif which == 'deleted_at_source':
            self.store.commit_page('work', None, [self.store.tombstone('work', 'msg-gone-000001')])
        else:
            self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')

    def left(self, gone, other):
        with self.store.connect() as db:
            one = lambda sql, *args: min(1, db.execute(sql, args).fetchone()[0])
            out = {}
            for store, tie in EVERY:
                if store == 'preparation_calls':
                    out[store, tie] = one('SELECT count(*) FROM preparation_calls WHERE job_id=?', 'job-' + tie)
                elif store == 'profile_runs.evidence':
                    out[store, tie] = one('SELECT count(*) FROM profile_runs WHERE run_id=? AND evidence IS NOT NULL', 'run-' + tie)
                elif store == 'run_turns':
                    out[store, tie] = one('SELECT count(*) FROM run_turns WHERE run_id=? AND text IS NOT NULL', {'given': 'run-given', 'read': 'job-read', 'other': 'run-kept'}[tie])
                elif store == 'runtime_items':  # whole or not at all: one item left of three would be a broken conversation
                    n = db.execute('SELECT count(*) FROM runtime_items WHERE session=?', ('run-given' if tie == 'given' else 'job-' + tie,)).fetchone()[0]
                    out[store, tie] = n // 3 if n in (0, 3) else n
                elif store == 'run_inputs':
                    out[store, tie] = one('SELECT count(*) FROM run_inputs WHERE event_id=?', gone if tie == 'gone' else other)
                elif store == 'memory_use':
                    out[store, tie] = one("SELECT count(*) FROM memory_use WHERE kind='signal' AND row_id=?", str(gone if tie == 'gone' else other))
                elif store == 'entities':
                    out[store, tie] = one('SELECT count(*) FROM entities WHERE id=?', self.entity[tie])
                elif store == 'entity_id':
                    out[store, tie] = min(1, sum(one(f'SELECT count(*) FROM {table} WHERE {column}=?', self.entity[tie]) for table, _, column in core.ENTITY_REFS))
                elif store == 'outcomes':
                    out[store, tie] = one("SELECT count(*) FROM outcome_links l JOIN outcomes o ON o.id=l.outcome_id WHERE l.kind='event' AND l.id=? "
                                          'AND o.note IS NOT NULL', str(gone if tie == 'gone' else other))
                elif store == 'action_effects':
                    out[store, tie] = one("SELECT count(*) FROM action_effects WHERE anchor_kind='event' AND anchor_id=?", str(gone if tie == 'gone' else other))
                else:
                    out[store, tie] = one('SELECT count(*) FROM first_pass WHERE event_id=?', gone if tie == 'gone' else other)
            return out

    def test_every_delete_against_every_kept_store(self):
        for which in (*DELETES, *LIKE):
            n = DELETES.index(LIKE.get(which, which))
            with self.subTest(which):
                self.setUp()
                gone, other = self.fill()
                self.assertEqual(self.left(gone, other), dict.fromkeys(EVERY, 1))  # all there before
                self.delete(which)
                self.assertEqual(self.left(gone, other), {key: want[n] for key, want in EVERY.items()})

    def test_an_exclusion_merged_into_a_newer_reading_keeps_everything(self):
        gone, other = self.fill()
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'work', ['msg-gone-000001'], reason='notification_update_merged')
        self.assertEqual(self.left(gone, other), dict.fromkeys(EVERY, 1))

    def test_the_ties_read_sealed_rows_as_stored(self):
        """A to-do's event ids stored as text, and a tool's output that is JSON inside a string, still tie."""
        gone, _ = self.fill()
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([str(gone)]), 'card-todo'))
            db.execute("UPDATE preparation_calls SET result=? WHERE job_id='job-id'",
                       (json.dumps({'content': [{'type': 'text', 'text': names(gone)}]}),))
            found = experience.messages(db, [gone])
            self.assertEqual(found[gone]['names'], {'msg-gone-000001', 'thread-gone-0001', '<msg-gone-000001@mail.example>'})
            self.assertEqual(experience.forget_messages(db, found)['calls'], 7)  # todo, read, id, source, thread, page, subject


class Fingerprints(unittest.TestCase):
    """A row with no link goes only when its text carries the message; the fingerprints are never kept."""
    add, build = tg.Graph.add, tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)

    def calls(self, *texts):
        with self.store.connect() as db:
            db.executemany("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,'c1','browser','{}',?,?)",
                           [(f'job-{n}', text, tg.at(1)) for n, text in enumerate(texts)])

    def exclude(self, *source_ids):
        with self.store.connect() as db:
            self.store.exclude_sources(db, 'work', list(source_ids), reason='owner_exclude_rule')
            return [row[0] for row in db.execute('SELECT job_id FROM preparation_calls ORDER BY job_id')]

    def test_a_run_on_another_mailboxes_message_with_the_same_subject_stays(self):
        """It names that message, which says the same: nothing shows it read the one that goes. Without it, or with words only that one has, it goes."""
        subject, body = 'Your monthly invoice is ready now', ' '.join(f'word{n}' for n in range(40))
        with self.store.connect() as db:
            for n, (source, text) in enumerate((('one', body), ('two', 'Something else'))):
                db.execute("INSERT INTO events(id,account_id,source_id,kind,occurred_at,ingested_at,title,body,metadata,content_hash) VALUES(?,?,?,'gmail.message',?,?,?,?,'{}',?)",
                           (9001 + n, source, f'invoice-{source}-mail', '2026-12-20T10:00:00+00:00', '2026-12-20T10:00:00+00:00', subject, text, source))
            for run, evidence in (('two', {'event_id': 9002, 'title': subject}), ('nobody', {'title': subject}), ('quotes', {'event_id': 9002, 'text': body}), ('one', {'event_id': 9001})):
                db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence) VALUES(?,'ok','2099-01-01T00:00:00+00:00','2099-01-01T00:00:00+00:00',?)",
                           ('invoice-' + run, json.dumps(evidence)))
            experience.forget_messages(db, experience.messages(db, [9001]))
            left = [r[0] for r in db.execute("SELECT run_id FROM profile_runs WHERE run_id LIKE 'invoice-%' AND coalesce(evidence,'')!=''")]
        self.assertEqual(left, ['invoice-two'])

    def test_a_short_generic_subject_alone_does_not_match(self):
        self.add(message('msg-short-00001', 'work', LEE, 2, 'thread-short-001', 'Re: hi', ''))
        self.build()
        with self.store.connect() as db:
            gone = tg.Graph.ids(self, ['msg-short-00001'])[0]
            self.assertEqual(experience.messages(db, [gone])[gone]['prints'], set())
        self.calls('Subject: Re: hi', names(gone))
        self.assertEqual(self.exclude('msg-short-00001'), ['job-0'])  # a message with no readable text: the exact links only

    def test_a_sender_exclusion_over_many_messages_keeps_unrelated_steps(self):
        bodies = [f'Order {n} for the north warehouse is packed and leaves on {day} morning with the usual carrier, '
                  f'tracking number {1000 + n} follows once the van is loaded at dock {n % 4}.'
                  for n, day in ((n, ('Monday', 'Tuesday', 'Friday')[n % 3]) for n in range(30))]
        self.add(*[message(f'msg-many-{n:07d}', 'work', LEE, 2, f'thread-many-{n:04d}', f'Order {n} shipped', body) for n, body in enumerate(bodies)])
        self.build()
        self.calls('Search results for "warehouse": 12 hits about pallets, docks and carriers',
                   'Calendar: Monday morning call with the carrier about the van',
                   'Page: ' + bodies[17][20:150].upper(),
                   'Order 4 shipped')  # a subject of three words: too generic to be its own
        self.assertEqual(self.exclude(*[f'msg-many-{n:07d}' for n in range(30)]), ['job-0', 'job-1', 'job-3'])

    def test_a_text_carries_a_message_exactly_when_one_of_its_runs_is_in_it(self):
        """Only the runs around a fingerprint's longest word are compared: the same answer as comparing every run, also with
        words that repeat, a run at either end, one cut short, and one with another word in it."""
        rnd, seen = random.Random(11), collections.Counter()
        words = ['a', 'be', 'see', 'deed', 'eerie', 'fffff', 'ggggg', 'hhhhhh']  # few words: runs that nearly match are common
        for _ in range(3000):
            title, body = (' '.join(rnd.choices(words, k=rnd.randrange(0, top))) for top in (8, 40))
            prints = experience._fingerprints(title, body)
            text = rnd.choices(words, k=rnd.randrange(0, 60))
            if prints and rnd.random() < .7:
                source = experience._words(rnd.choice((title, body)))
                part = source[:rnd.randrange(4, 40)]
                if part and rnd.random() < .4:
                    part[rnd.randrange(len(part))] = rnd.choice(words)
                at = rnd.choice((0, len(text), rnd.randrange(len(text) + 1)))
                text[at:at] = part
            every = any((size, value) == (size, experience._said(text[i:i + size])) for size, value, *_ in prints for i in range(len(text) - size + 1))
            self.assertEqual(experience._carries(text, experience._by_word(prints)), every, (title, body, text))
            seen[every] += 1
        self.assertGreater(min(seen[True], seen[False]), 300)

    def test_only_the_runs_around_a_messages_longest_word_are_compared(self):
        """What this costs follows what a text shares with the message, not its length: one evening's emptied trash took half
        a minute beside a month of tool calls."""
        prints, compared = experience._by_word(experience._fingerprints(SUBJECT, BODY)), []

        class Words(list):
            def __getitem__(self, key):
                compared.append(key)
                return super().__getitem__(key)
        self.assertTrue(prints)
        self.assertFalse(experience._carries(Words(['other', 'words', 'here'] * 5000), prints))
        self.assertEqual(compared, [])
        self.assertTrue(experience._carries(Words(['other', 'words'] * 5000 + experience._words(BODY)), prints))
        self.assertLess(len(compared), 20)

    def test_nothing_of_the_fingerprints_is_written(self):
        self.add(message('msg-gone-000001', 'work', LEE, 2, 'thread-gone-0001', SUBJECT, BODY))
        self.build()
        self.calls(PAGE, 'A page about something else')
        with self.store.connect() as db:
            before = set(db.iterdump())
            prints = experience.messages(db, tg.Graph.ids(self, ['msg-gone-000001']))
            hashes = {str(h) for found in prints.values() for _, h, *_ in found['prints']}
        self.assertTrue(hashes)
        with self.assertNoLogs(level='DEBUG'):
            self.assertEqual(self.exclude('msg-gone-000001'), ['job-1'])
        with self.store.connect() as db:
            after = list(db.iterdump())
        # Only the bookkeeping of the event's own delete (change stamps, the search index, the Graph's publish fence:
        # a counter, stamps.removed; Admin's: that something changed) is new
        new = {line.split('"')[1] for line in set(after) - before}
        self.assertLessEqual(new, {'data_stamps', 'sqlite_sequence', 'event_search_data', 'event_search_idx', 'graph_edits', 'admin_state'})
        self.assertFalse([line for line in after if any(h in line for h in hashes)])


if __name__ == '__main__':
    unittest.main()
