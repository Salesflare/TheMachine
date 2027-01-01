"""Does the owner still use what they pay for (machine/routines/unused.py)? Which subscriptions may be asked about, when nothing may be said, and the to-do.
The made-up Machine is the one of evals/proactive/look-further/unused.py; the small model is a stand-in. No network."""
import datetime as dt
import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine import steps_apart
from machine.routines import subscriptions, unused
from machine.store import findings

spec = importlib.util.spec_from_file_location('unused_cases', Path(__file__).resolve().parent.parent / 'evals/proactive/look-further/unused.py')
made_up = importlib.util.module_from_spec(spec)
spec.loader.exec_module(made_up)
NOW = f'{made_up.TODAY}T10:00:00+00:00'


class Unused(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def store(self, **more):
        return made_up.machine(self.folder / f'{len(list(self.folder.iterdir()))}.sqlite3', **more)

    def found(self, store, today=made_up.TODAY):
        with mock.patch.object(unused, 'ASK', 20), store.connect() as db:
            return {r['name']: r for r in unused.look(db, [made_up.BROWSER], today.isoformat())}

    def test_what_was_open_once_and_not_since_and_nothing_else_speaks_of(self):
        kind_is_the_models = {'Movienest', 'Hostbarn', 'Boxstow', 'Teamdesk'}
        found = self.found(self.store())
        self.assertEqual(set(found), {n for n, c in made_up.CASES.items() if c[0]} | kind_is_the_models)
        self.assertEqual((found['Quillpad']['last'], found['Quillpad']['amount']), (made_up.day(80), '12.00'))

    def test_without_an_agreement_for_it_or_a_history_that_covers_it_nothing(self):
        self.assertEqual(self.found(self.store(consent=3)), {})     # what everybody agreed to so far
        self.assertEqual(self.found(self.store(silent=(40, 30))), {})  # paused, or another browser
        self.assertEqual(self.found(self.store(silent=(999, 50))), {})  # it does not go back far enough
        store = self.store()
        for change in ('last_seen=?', 'ended_at=?'):
            with store.connect() as db:
                db.execute(f'UPDATE browser_devices SET {change}', (made_up.day(20),))
            self.assertEqual(self.found(store), {})

    def test_what_was_decided_is_never_asked_again_also_at_another_price(self):
        store = self.store()
        with store.connect() as db:
            for name, choice in (('quillpad', 'keep'), ('learnably', 'cancel')):
                subscriptions.remember(db, name + '.example', choice, '3.00', 'EUR', NOW)
        self.assertFalse({'Quillpad', 'Learnably'} & set(self.found(store)))
        with store.connect() as db:
            db.execute("UPDATE admin_contracts SET said=json_set(said,'$.side','work') WHERE id='c:Kroniek'")
        self.assertNotIn('Kroniek', self.found(store))  # a to-do in Work may be seen by the team

    def test_only_the_invoice_reaches_the_model_and_only_a_clear_answer_counts(self):
        rows = [({'name': n}, 'invoice') for n in 'abcd']
        said = {'S1': {'used': 'site', 'seats': 1}, 'S2': {'used': 'site', 'seats': 5}, 'S3': {'used': 'other', 'seats': 1}, 'S4': {'used': 'site'}}
        self.assertEqual([r['name'] for r in unused.answers('Here: ' + json.dumps(said), rows)], ['a'])
        self.assertEqual(unused.answers('sorry', rows), [])

    def app(self, store):
        app = object.__new__(machine_main.App)
        app.store, app.config = store, {'accounts': store.accounts, 'openclaw_config': '/nowhere', 'timezone': 'UTC'}
        app.background_pause = app.history_hold = lambda *a, **k: None
        app.finding_model = None
        app.finding_reader = self.reader
        return app

    def reader(self, config, text):
        self.read.append(text)
        return json.dumps({f'S{n}': {'used': 'site' if made_up.CASES[name][1] else 'other', 'seats': 5 if name == 'Teamdesk' else 1}
                           for n, name in re.findall(r'^S(\d+) \| <<<(\w+)>>>', text, re.M)})

    def test_one_question_a_week_with_keep_and_cancel(self):
        store, self.read = self.store(), []

        def finder(of, name, *given):
            with of.connect() as db:
                return steps_apart._finder(db, name, *given)
        with mock.patch('machine.steps_apart.finder', finder), mock.patch('timeutil.now', return_value=NOW), mock.patch('timeutil.clock', return_value=dt.datetime.fromisoformat(NOW)):
            self.assertEqual(self.app(store).look_further_unused(), 'asked')
            self.assertIsNone(self.app(store).look_further_unused())  # not before next week
        with store.connect() as db:
            todo, = db.execute('SELECT * FROM suggestions').fetchall()
            item, = db.execute('SELECT * FROM subs_items').fetchall()
            view = subscriptions.view(db, todo['id'], [r[0] for r in db.execute("SELECT metadata FROM events WHERE kind='routine.subscriptions'")])
            self.assertEqual(db.execute('SELECT state,vein FROM findings').fetchone()[:], ('shown', 'unused'))
            self.assertEqual(findings.state(db, 'look_further', 'unused'), str(made_up.TODAY))
        self.assertEqual(todo['title'], 'Do you still use Umfragly?')  # the dearest
        self.assertIn('€25 a month', todo['body'])
        self.assertIn('I haven’t seen you open it in your browser since', todo['body'])
        self.assertEqual((item['key'], view['rows'][0]['name'], view['rows'][0]['choice']), ('umfragly.example', 'Umfragly', None))
        self.assertEqual(len(self.read), 1)
        for word in ('browser history', 'last open', made_up.day(95), 'news.example'):
            self.assertNotIn(word, self.read[0])
        self.assertNotIn('Umfragly', self.found(store))  # asked once


if __name__ == '__main__':
    unittest.main()
