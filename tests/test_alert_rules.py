"""What the owner said about an alert holds for the next one (machine/learning/alert_rules.py): kept by the review that makes the fact,
matched by plain code. No model is asked."""
import tempfile
import unittest
from pathlib import Path

import machine.main as a
from machine import system_logs
from machine.learning import alert_rules
from machine.prompts import batch_review as prompts

NOTE = 'no more of these when I can do nothing'


def finding(name, kind='out_of_memory', **more):
    return {'key': f'{kind}:{name}', 'kind': kind, 'name': name.removesuffix('.service'), 'unit': name, 'count': 1, 'last_at': '2026-12-20T09:00:00+00:00', **more}


class AlertRulesTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = a.Store(Path(temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App)
        self.app.store, self.app.config = self.store, {'accounts': []}
        self.assertEqual(self.alert(finding('backup.service')), 1)
        with self.store.connect() as db:
            self.card = db.execute("SELECT id FROM suggestions WHERE dedupe_key LIKE 'syslog:%'").fetchone()[0]
        self.store.decide(self.card, 'reject', NOTE, 'note', 'dashboard')

    def alert(self, found):
        return self.store.system_log_cards('gateway', [found], per_day=50)

    def learn(self, **alerts):
        return self.app.remember_fact_action('remember_fact', {'text': 'No to-do for memory trouble you can do nothing about.', 'decision_id': 'note', 'quote': NOTE,
                                                               'alerts': alerts})

    def test_the_note_says_which_alert_it_is_about_and_the_review_is_told_what_to_add(self):
        notes = self.store.notes_to_learn()
        self.assertIn('alert {"kind": "out_of_memory", "unit": "backup.service"}', notes)
        self.assertIn(prompts.ALERT_NOTES, prompts.batch_prompt([], [], {}, {}, notes=notes))
        self.assertNotIn(prompts.ALERT_NOTES, prompts.batch_prompt([], [], {}, {}, notes='- Not needed: "x". They wrote: "y" (decision_id d)'))

    def test_a_rule_for_any_unit_covers_that_kind_only_and_not_one_that_is_down(self):
        self.assertTrue(self.learn(kind='out_of_memory', unit='any')['alerts'])
        self.assertEqual(self.alert(finding('sync.service')), 0)
        self.assertEqual(self.alert(finding('sync.service', down=True)), 1)  # nothing was left behind by the covered one
        self.assertEqual(self.alert(finding('mail.service', 'gave_up', down=True)), 1)

    def test_a_rule_for_one_unit_leaves_the_others(self):
        self.learn(kind='out_of_memory', unit='backup.service')
        with self.store.connect() as db:
            self.assertTrue(alert_rules.covers(db, finding('backup.service')))
            self.assertIsNone(alert_rules.covers(db, finding('sync.service')))

    def test_forgetting_the_fact_brings_the_alerts_back(self):
        fact = self.learn(kind='out_of_memory', unit='any')['id']
        self.store.forget_fact(fact)
        self.assertEqual(self.alert(finding('sync.service')), 1)

    def test_a_review_can_only_end_the_alerts_the_note_is_on(self):
        self.assertFalse(self.learn(kind='stays_failed', unit='any')['alerts'])
        self.assertFalse(self.learn(kind='out_of_memory', unit='other.service')['alerts'])
        other = self.store.suggest('mail', 'Pay the vendor', 'Body', [1])['id']
        self.store.decide(other, 'reject', NOTE, 'note-2', 'dashboard')
        with self.store.connect() as db:
            self.assertFalse(alert_rules.save(db, 1, 'note-2', {'kind': 'out_of_memory', 'unit': 'any'}))
        self.assertEqual(self.alert(finding('sync.service')), 1)

    def test_a_fact_kept_before_is_sorted_once_by_the_next_review(self):
        fact = self.app.remember_fact_action('remember_fact', {'text': 'No to-do for memory trouble.', 'decision_id': 'note', 'quote': NOTE})['id']
        self.assertEqual(self.alert(finding('sync.service')), 1)
        self.assertIn(f'Kept earlier as fact {fact}: "No to-do for memory trouble.", alert {{"kind": "out_of_memory"', self.store.notes_to_learn())
        self.assertTrue(self.app.remember_fact_action('remember_fact', {'id': fact, 'alerts': {'kind': 'out_of_memory', 'unit': 'any'}})['alerts'])
        self.assertEqual((self.store.notes_to_learn(), self.alert(finding('mail.service'))), ('', 0))

    def test_one_that_is_about_none_is_not_asked_again(self):
        fact = self.app.remember_fact_action('remember_fact', {'text': 'The backup moved to the evening.', 'decision_id': 'note', 'quote': NOTE})['id']
        self.app.remember_fact_action('remember_fact', {'id': fact, 'alerts': 'none'})
        self.assertEqual((self.store.notes_to_learn(), self.alert(finding('sync.service'))), ('', 1))

    def test_a_rule_lives_on_in_the_fact_it_was_condensed_into(self):
        fact = self.learn(kind='out_of_memory', unit='any')['id']
        with self.store.connect() as db:
            into = db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) SELECT 'Condensed',decision_id,suggestion_id,created_at,kind FROM facts WHERE id=?", (fact,)).lastrowid
            db.execute("UPDATE facts SET removed_at='2026-12-21T00:00:00+00:00',merged_into=? WHERE id=?", (f'fact:{into}', fact))
        self.assertEqual(self.alert(finding('sync.service')), 0)

    def test_every_kind_the_logs_report_can_have_a_rule(self):
        self.assertEqual(set(alert_rules.KINDS), {'crashed', 'hyprland_config', *system_logs.RANK})


if __name__ == '__main__':
    unittest.main()
