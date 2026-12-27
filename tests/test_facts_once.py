"""A note from the owner's own messages is kept once (machine/learning/history_notes.py said_again), older doubles are joined
once (machine/learning/facts_once.py), and what a newer message set aside is one line with one Undo (learning_loop.together)."""
import json
import unittest

import test_history_notes as notes
from machine.learning import facts_once, history_notes
from machine.learning import loop as learning_loop
from machine.search import embeddings
from machine.store.facts import history_fact

PITCH = 'We make Tideline, a route planner and logbook for small ferries'
WORDS = ('You make Tideline, a route planner and logbook for small ferries.', 'You are building Tideline: a Route Planner with a logbook for small ferries.',
         'Tideline is your route planner and logbook for small ferries.')
LATER = 'Tideline now runs on tablets only, we dropped the phone version'


class FactsOnce(unittest.TestCase):
    mail, in_, model, learn, facts, listed = (vars(notes.HistoryNotes)[n] for n in ('mail', 'in_', 'model', 'learn', 'facts', 'listed'))

    def setUp(self):
        notes.HistoryNotes.setUp(self)

    def saved(self, text, event_id, day, quote=PITCH, side='work', node=None):
        with self.store.connect() as db:
            learning_loop.ensure(db)
            fact_id = history_fact(db, text, False, False, event_id, day, quote, side, node)
            db.execute('UPDATE facts SET created_at=? WHERE id=?', (day + 'T12:00:00+00:00', fact_id))  # learned the day it was written
            return fact_id

    def row(self, fact_id):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM facts WHERE id=?', (fact_id,)).fetchone())

    def changes(self):
        with self.store.connect() as db:
            return learning_loop.recent(db)

    def test_the_same_words_again_give_no_second_note_only_a_newer_date(self):
        first = self.saved(WORDS[0], self.mail(200, PITCH + '.'), '2026-03-30')
        event = self.mail(20, f'Hi, {PITCH.upper()}!')
        found = self.learn(self.model([{'kind': 'fact', 'text': WORDS[1], 'quote': PITCH.upper()}]))
        self.assertEqual(([f['id'] for f in self.facts()], found['dropped'].get('said_again')), ([first], 1))
        self.assertEqual(self.row(first)['decision_id'].split(':')[1], '2026-03-30')  # its words keep their own day
        with self.store.connect() as db:
            fact = history_notes.source_times(db, [self.row(first)])[0]
            self.assertEqual(fact['source_at'][:10], '2026-09-26')  # and it holds from the newest
            self.assertIn(event, json.loads(db.execute('SELECT value FROM learning_state WHERE key=?', (f'{history_notes.EVIDENCE}:{first}',)).fetchone()[0]))

    def test_the_same_words_that_say_more_or_hold_for_someone_else_stay(self):
        a = {'text': 'You close on Mondays.', 'quote': 'we close on Mondays and ship on Tuesdays'}
        self.assertFalse(history_notes.said_again(a, {**a, 'text': 'You ship on Tuesdays.'}))
        self.assertFalse(history_notes.said_again({**a, 'text': 'You close on Mondays at 5.'}, a))
        self.assertFalse(history_notes.said_again(a, {'text': a['text'], 'quote': 'closed on Mondays'}))
        self.saved(WORDS[0], self.mail(200, PITCH + '.'), '2026-03-30', node=notes.WALTER)
        self.mail(20, PITCH + '.')
        self.learn(self.model([{'kind': 'fact', 'text': WORDS[1], 'quote': PITCH}]))
        self.assertEqual([f['scope'] for f in self.facts()], ['with:' + notes.WALTER, 'area'])

    def test_what_a_newer_message_ended_stays_ended_when_older_words_come_again(self):
        old, new = self.saved(WORDS[0], self.mail(200, PITCH + '.'), '2026-03-30'), self.saved('Tideline runs on tablets only.', self.mail(50, LATER), '2026-08-27', LATER)
        with self.store.connect() as db:
            learning_loop.mark_outdated(db, 'r', {'target': old, 'by': new, 'why': 'x'}, {})
        self.mail(100, PITCH + '.')
        found = self.learn(self.model([{'kind': 'fact', 'text': WORDS[1], 'quote': PITCH}]))
        self.assertEqual(([f['id'] for f in self.facts()], found['dropped'].get('older_than_learned')), ([new], 1))

    def test_older_doubles_are_joined_into_the_oldest_once_with_undo(self):
        ids = [self.saved(t, self.mail(200 - 10 * n, PITCH + '.'), f'2026-0{n + 3}-01') for n, t in enumerate(WORDS)]
        other = self.saved('You make Tideline for ferries in 12 ports.', 4000, '2026-05-01')  # says more
        home = self.saved(WORDS[1] + ' Too.', 4001, '2026-05-01', side='personal')
        with self.store.connect() as db:
            facts_once.run(db)
        self.assertEqual([f['id'] for f in self.facts()], [ids[0], other, home])
        self.assertEqual([self.row(i)['merged_into'] for i in ids[1:]], [f'same:{ids[0]}'] * 2)
        with self.store.connect() as db:
            self.assertIsNone(facts_once.run(db))  # once
        change, = self.changes()
        self.assertEqual((change['kind'], change['line']), ('joined', [learning_loop.JOINED_LINE, 2]))
        self.store.undo_learning(change['id'])
        self.assertEqual([f['id'] for f in self.facts()], [*ids, other, home])
        self.assertIsNone(self.row(ids[0])['confirmed_at'])

    def test_one_the_owner_kept_stays_as_it_is(self):
        first, second = (self.saved(WORDS[n], self.mail(200 - 10 * n, PITCH + '.'), f'2026-0{n + 3}-01') for n in (0, 1))
        with self.store.connect() as db:
            db.execute('UPDATE facts SET kept_at=? WHERE id=?', (notes.NOW.isoformat(), second))
        with self.store.connect() as db:
            facts_once.run(db)
        self.assertEqual([f['id'] for f in self.facts()], [second])
        self.assertIsNotNone(self.row(first)['removed_at'])

    def test_what_one_message_set_aside_is_one_line_with_one_undo(self):
        old = [self.saved(t, self.mail(200 - 10 * n, PITCH + '.'), f'2026-0{n + 3}-01') for n, t in enumerate(WORDS)]
        event = self.mail(50, LATER)
        new = self.saved('Tideline runs on tablets only.', event, '2026-08-27', LATER)
        with self.store.connect() as db:
            for target in old:
                learning_loop.mark_outdated(db, 'r', {'target': target, 'by': new, 'why': 'A newer message of yours says otherwise.'}, {})
        change, = self.changes()
        self.assertEqual((change['line'], change['gone'], change['event_id'], change['why'], change['undone']),
                         (['Now: {}', 'Tideline runs on tablets only.'], list(WORDS), event, '', False))
        self.store.undo_learning(change['id'])
        self.assertEqual([f['id'] for f in self.facts()], [old[0], new])  # back, and once: they are one sentence
        self.assertEqual([c['undone'] for c in self.changes() if c['kind'] == 'outdated'], [True])

    def test_the_closest_in_meaning_is_shown_to_the_review_which_decides(self):
        near = self.saved('Saturday slots are closed.', 4000, '2026-03-01', 'Saturday slots are closed')
        for n in range(4):
            self.saved(f'Weekend bookings go through Pat{n}.', 4001 + n, '2026-03-02', f'weekend bookings go through Pat{n}')
        self.store.config = {**notes.CONFIG, 'embeddings': {'url': 'http://127.0.0.1:9', 'model': 'm', 'dims': 2}}
        with self.store.connect() as db:
            for f in self.facts():
                db.execute('INSERT INTO fact_vectors(fact_id,model,vector) VALUES(?,?,?)', (f['id'], 'm:2', embeddings.pack([1.0, 0.0] if f['id'] == near else [0.0, 1.0])))
        item = {'text': 'You take no weekend bookings.', 'quote': 'no weekend bookings', 'area': 'work', 'about': '', 'at': notes.NOW.isoformat()}
        with self.store.connect() as db:
            current = [dict(r) for r in db.execute('SELECT * FROM facts')]
        self.assertNotIn(near, [t.get('id') for t in history_notes.twin_notes([item], current)])
        with notes.patch.object(embeddings, 'embed', lambda settings, texts, timeout=0: [[1.0, 0.0] for _ in texts]):
            meaning = history_notes.closest_by_meaning(self.store, [item], current, self.store.config['embeddings'])
        shown = history_notes.twin_notes([item], current, meaning)
        self.assertEqual((shown[1]['id'], len(shown)), (near, 4))  # first of the same number of notes: no longer a prompt
        self.assertEqual(history_notes.closest_by_meaning(self.store, [item], current, self.store.config['embeddings']), {})  # no server there: by words


if __name__ == '__main__':
    unittest.main()
