"""The one-time pass that moves notes about the owner off the pages of the people they told them to (machine/learning/history_untie.py):
only current notes from the owner's own messages kept with one record by that pass reach the model, only a plain
"owner" makes one the owner's own, in the most private of its area and its person's (a note whose privacy isn't known
stays), a reply that is not the JSON asked writes nothing and stops the run, and one entry under Learning, Changes puts
back what the owner hasn't changed since."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from seams import patch_everywhere

from machine.learning import ai_learnings
from machine.learning import history_untie  # noqa: E402
from machine.learning import loop as learning_loop
import machine.main as machine_main
from machine.learning import team_learnings
from machine import timeutil
from machine.app.review_facts import ReviewFacts
from machine.store.facts import history_fact

NOW = dt.datetime(2026, 10, 16, 12, tzinfo=dt.timezone.utc)
CONFIG = {'accounts': [{'id': 'work', 'email': 'sam@acme.example', 'boundary': 'work:acme'}], 'owner_name': 'Sam Owner'}
WALTER, PAT, NOEL, GLOBEX = 'email:walter@client.example', 'email:pat@home.example', 'email:noel@else.example', 'org:globex.example'


class HistoryUntie(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.config = CONFIG
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, CONFIG
        started = patch_everywhere(timeutil, 'now', lambda: NOW.isoformat())
        started.start()
        self.addCleanup(started.stop)
        with self.store.connect() as db:  # a Work client, a Personal friend, someone of no known side, a company
            for node, name, kind, side in ((WALTER, 'Walter Client', 'person', 'work'), (PAT, 'Pat Friend', 'person', 'personal'),
                                           (NOEL, 'Noel Unknown', 'person', None), (GLOBEX, 'Globex', 'org', 'work')):
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,0,?)',
                           (node, kind, name, json.dumps({'side': side} if side else {})))
        self.n = 0

    def note(self, text, quote, node=WALTER, side='work'):
        self.n += 1
        with self.store.connect() as db:
            return history_fact(db, text, False, False, 9000 + self.n, '2026-10-01', quote, side, node, 'history:whatsapp')

    def current(self):
        with self.store.connect() as db:
            return {r['id']: r['merged_into'] for r in db.execute('SELECT id,merged_into FROM facts WHERE removed_at IS NULL')}

    def row(self, fact_id):
        with self.store.connect() as db:
            return tuple(db.execute('SELECT scope,side,text FROM facts WHERE id=?', (fact_id,)).fetchone())

    def owner_says(self, *ids):
        def ask(prompt):
            asked = json.loads(prompt[prompt.index('['):])
            return json.dumps({str(a['id']): 'owner' if a['id'] in ids else 'them' for a in asked})
        return ask

    def test_only_notes_about_the_owner_become_theirs_as_private_as_they_were_and_undo_puts_them_back(self):
        product = self.note('Your product is open source.', 'our product is open source')
        family = self.note('Your daughter starts school in May.', 'my daughter starts school in May', PAT)  # marked work, a Personal friend
        choir = self.note('You sing in a choir.', 'I sing in a choir', GLOBEX, 'personal')  # a Personal note: Personal wherever it was
        pitch = self.note('Your app runs on every phone.', 'our app runs on every phone', GLOBEX)  # a company: privacy not known
        unknown = self.note('Your office moved to the harbor.', 'our office moved to the harbor', NOEL)  # a person of no known side
        rate = self.note('Walter Client pays 90 an hour.', 'for you the rate stays at 90 an hour')
        price = self.note('A site visit costs 40 euros.', 'a site visit is 40 euros')  # told to them, no name: still theirs
        edited = self.note('Your shop is closed on Mondays.', 'the shop is closed on Mondays')
        untied = self.note('Your crew never works after dark.', 'our crew never works after dark')
        general = self.note('You invoice on the first working day.', 'we invoice on the first working day', None)  # everyone's: never asked
        self.store.edit_fact(edited, 'Your shop is closed on Mondays, all year.')  # the owner's words: stays as it is
        self.store.fact_unlink(untied, WALTER)  # the owner said it isn't about them: stays as it is
        prompts = []

        def ask(prompt):
            prompts.append(prompt)
            asked = json.loads(prompt[prompt.index('['):])
            self.assertEqual({a['id'] for a in asked}, {product, family, choir, pitch, unknown, rate, price})
            self.assertEqual({a['id']: a['kept_with'] for a in asked}[pitch], 'Globex')
            self.assertIn('our product is open source', prompt)  # the owner's own words go with each note
            return json.dumps({str(product): 'owner', str(family): ' Owner ', str(choir): 'owner', str(pitch): 'owner', str(unknown): 'owner',
                               str(rate): 'them', str(price): 'not sure', str(edited): 'owner', str(general): 'owner'})

        with self.store.connect() as db:
            self.assertTrue(history_untie.due(db))
        self.assertEqual(self.app.fact_ties_run(ask, history_untie), {'moved': 3})
        self.assertEqual(len(prompts), 1)
        self.assertEqual(set(self.current()), {product, family, choir, pitch, unknown, rate, price, edited, untied, general})  # nothing removed
        self.assertEqual([self.row(i)[:2] for i in (product, family, choir, pitch, unknown, rate)],
                         [('area', 'work'), ('area', 'personal'), ('area', 'personal'), ('with:' + GLOBEX, 'work'), ('with:' + NOEL, 'work'), ('with:' + WALTER, 'work')])
        self.assertEqual(self.on_pages(), {pitch, unknown, rate, price, edited})  # the owner's own are off the pages, in Learning, Facts
        with self.store.connect() as db:
            self.assertFalse(history_untie.due(db))  # once
            checked = history_untie.checked(db)  # for a connected AI (machine/ai/records.py): whose a note is, as far as this pass or the owner said
            facts = {r['id']: dict(r) for r in db.execute('SELECT id,kept_at,created_at FROM facts')}
            self.assertEqual({i for i in (pitch, unknown, rate, price, edited) if checked(facts[i])}, {rate, edited})
            self.assertTrue(checked({**facts[price], 'created_at': '2999-01-01T00:00:00+00:00'}))  # filed since: asked as it was read
        change = self.store.snapshot([])['learning_changes'][0]
        self.assertEqual((change['kind'], change['line']), ('aside', [learning_loop.ASIDE_LINE, 3]))
        self.store.undo_learning(change['id'])
        self.assertEqual([self.row(i)[:2] for i in (product, family, choir)],
                         [('with:' + WALTER, 'work'), ('with:' + PAT, 'work'), ('with:' + GLOBEX, 'personal')])
        self.assertEqual(self.on_pages(), {pitch, unknown, rate, price, edited, product, family, choir})

    def test_undo_leaves_a_note_the_owner_edited_after_the_move_as_theirs(self):
        product = self.note('Your product is open source.', 'our product is open source')
        family = self.note('Your daughter starts school in May.', 'my daughter starts school in May', PAT)
        self.assertEqual(self.app.fact_ties_run(self.owner_says(product, family), history_untie), {'moved': 2})
        self.store.edit_fact(product, 'Your product is open source under the AGPL.')
        self.store.undo_learning(self.store.snapshot([])['learning_changes'][0]['id'])
        self.assertEqual(self.row(product), ('area', 'work', 'Your product is open source under the AGPL.'))  # the edit stays theirs, off the page
        self.assertEqual(self.row(family)[:2], ('with:' + PAT, 'work'))
        self.assertEqual(self.on_pages(), {family})

    def test_a_family_note_from_a_personal_page_never_reaches_work_before_or_after_the_move(self):
        family = self.note('Your daughter starts school in May.', 'my daughter starts school in May', PAT)  # marked work by mistake
        product = self.note('Your product is open source.', 'our product is open source')
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                       "VALUES('t1','t1','Plan the school launch','','[]','[\"work\"]','pending',?)", (NOW.isoformat(),))

        def work_readers():
            with self.store.connect() as db:
                team = ' '.join(r[0] for r in db.execute(f"SELECT text FROM facts WHERE removed_at IS NULL AND kind='fact' {team_learnings._FACT_FORMS[team_learnings._fact_form(db)]}"))
                ai = ' '.join(f['text'] for f in ai_learnings.learnings(db, CONFIG['accounts'], 'work', lambda text, origin: text)['facts'])
            prep = self.store.facts_for('t1', 'fact', None, accounts=CONFIG['accounts'])
            review = ReviewFacts(self.app).standing()  # a review of Work accounts only
            return {'prep': prep, 'review': review, 'ai': ai, 'team': team}

        for where, text in work_readers().items():
            self.assertNotIn('daughter', text, where)
        self.assertEqual(self.app.fact_ties_run(self.owner_says(family, product), history_untie), {'moved': 2})
        after = work_readers()
        for where, text in after.items():
            self.assertNotIn('daughter', text, where)
        for where in ('review', 'ai', 'team'):  # the owner's own Work note does reach Work
            self.assertIn('Your product is open source.', after[where], where)

    def test_a_reply_that_is_not_the_json_asked_writes_nothing_stops_the_run_and_is_tried_a_few_times(self):
        for n in range(history_untie.BATCH + 1):  # two batches
            self.note(f'Your product {n} is open source.', f'our product {n} is open source')
        for n in range(history_untie.TRIES):
            prompts = []
            with self.store.connect() as db:
                self.assertTrue(history_untie.due(db))
            self.assertEqual(self.app.fact_ties_run(lambda prompt: prompts.append(prompt) or 'I am not sure.', history_untie), {'error': 'bad_answer'})
            self.assertEqual(len(prompts), 1)  # the second batch is never paid for
        with self.store.connect() as db:
            self.assertFalse(history_untie.due(db))
        self.assertEqual(self.on_pages(), set(self.current()))

    def test_with_no_such_note_it_is_done_without_a_turn(self):
        self.note('You invoice on the first working day.', 'we invoice on the first working day', None)
        self.assertEqual(self.app.fact_ties_run(lambda prompt: self.fail('no turn'), history_untie), {'moved': 0})
        with self.store.connect() as db:
            self.assertFalse(history_untie.due(db))

    def on_pages(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute(
                'SELECT a.fact_id FROM fact_about a JOIN facts f ON f.id=a.fact_id WHERE f.removed_at IS NULL AND a.removed_at IS NULL')}


class ReviewArea(unittest.TestCase):
    """A review of Work accounts only never reads a Personal fact of the owner's; one that also reads a Personal account
    does, as before."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        with self.store.connect() as db:
            for n, (text, quote, side) in enumerate((('You sing in a choir on Wednesdays.', 'I sing in a choir on Wednesdays', 'personal'),
                                                     ('You invoice on the first working day.', 'we invoice on the first working day', 'work'))):
                history_fact(db, text, False, False, 9100 + n, '2026-10-01', quote, side, None, 'history:email')

    def test_work_only_review_leaves_personal_facts_out(self):
        self.app.config = self.store.config = CONFIG
        text = ReviewFacts(self.app).standing()
        self.assertIn('invoice', text)
        self.assertNotIn('choir', text)
        both = {**CONFIG, 'accounts': CONFIG['accounts'] + [{'id': 'home', 'email': 'sam@home.example', 'boundary': 'personal'}]}
        self.app.config = self.store.config = both
        self.assertIn('choir', ReviewFacts(self.app).standing())


if __name__ == '__main__':
    unittest.main()
