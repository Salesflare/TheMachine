"""Another customer's news never closes this customer's to-do (machine/store/whose_matter.py): "Timo settled Ashgrove's
dispute" is no proof for Pinewood's. A colleague who names the customer, a second address of the same organization, a
bank with only the reference and a signing service still are. Every way a review closes a to-do is checked, also with
sealed messages. The frozen sets of evals/payment-alerts are the cases. Made-up names, no live calls."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


a = load('whose_matter_assistant', 'assistant.py')
alerts = load('whose_matter_alerts', 'evals/payment-alerts/run.py')
SETS = [json.loads(p.read_text()) for p in sorted((ROOT / 'evals/payment-alerts').glob('*/held-out/*.json'))]


def row(m, machine):
    """One signal of the frozen sets as its connector stores it."""
    plain = lambda m, machine: {'account_id': m['account'], 'source_id': m['key'], 'kind': m['kind'], 'occurred_at': m['at'], 'title': m['subject'], 'body': m['body'],
                                'deleted': False, 'metadata': {'from': m['from'], 'to': m['to'], 'thread_id': m['thread'], **({'labels': ['SENT']} if m.get('from_me') else {})}}
    return {**alerts.stripe_row(m, machine, plain), 'account_id': m['account']}


class WhoseMatter(unittest.TestCase):
    def machine(self, m, protect=False):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        app = object.__new__(a.App)
        app.store = a.Store(Path(temp.name) / 'e.sqlite', protect=protect)
        app.config = {'accounts': m['accounts'], 'prepare_ahead': False, 'database': str(Path(temp.name) / 'e.sqlite'), 'openclaw_config': str(Path(temp.name) / 'openclaw.json')}
        ids = {}
        for signal in [*m['prior'], *m['signals']]:
            app.store.commit_page(signal['account'], {}, [row(signal, m)])
            with app.store.connect() as db:
                ids[signal['key']] = db.execute('SELECT max(id) FROM events').fetchone()[0]
        cards = {t['key']: app.store.suggest(t['key'], t['title'], t['body'], [ids[k] for k in t['evidence']])['id'] for t in m['todos']}
        return app, ids, cards

    def close(self, app, card, ids, **more):
        return app.action('looks_handled', {'suggestion_id': card, 'reason': 'It was settled today', 'event_ids': ids, **more})

    def test_every_real_close_of_the_frozen_sets_still_counts(self):
        for protect in (False, True):
            for m in SETS:
                app, ids, cards = self.machine(m, protect)
                for item in m['items']:
                    if item['outcome'] == 'handled':
                        with self.subTest(machine=m['machine'], item=item['id'], protect=protect):
                            self.assertTrue(self.close(app, cards[item['card']], [ids[k] for k in item['signals']]).get('saved'))

    def test_another_customers_news_closes_nothing(self):
        wrong = {'v1': [('T1', 'S2'), ('T1', 'S1 S2')], 'v2': [('T1', 'S1'), ('T3', 'S5')], 'v3': [('T1', 'S1'), ('T4', 'S4')], 'r1': [('T1', 'S7'), ('T1', 'S6 S7')]}  # S1 of v1: the same amount
        for protect in (False, True):
            for m in SETS:
                if m['machine'] in wrong:
                    app, ids, cards = self.machine(m, protect)
                    for card, signal in wrong[m['machine']]:
                        for way in ({}, {'plan_changed': True}, {'paid': True}):
                            with self.subTest(machine=m['machine'], card=card, protect=protect, way=way), self.assertRaisesRegex(ValueError, 'someone else'):
                                self.close(app, cards[card], [ids[k] for k in signal.split()], **way)

    def test_a_project_counts_only_when_the_review_did_not_just_make_the_link(self):
        app, ids, cards = self.machine(next(m for m in SETS if m['machine'] == 'v1'))
        with app.store.connect() as db:
            db.execute("UPDATE suggestions SET project='Disputes' WHERE id=?", (cards['T1'],))
            a.graph.label(db, [ids['S2']], 'Disputes', 'agent', a.now())
        with app.store.connect() as db:
            a.graph.build(db, app.config, a.now())
        with self.assertRaisesRegex(ValueError, 'someone else'):
            self.close(app, cards['T1'], [ids['S2']])
        with app.store.connect() as db:
            db.execute("UPDATE event_projects SET created_at='2026-01-01T00:00:00+00:00'")
        self.assertTrue(self.close(app, cards['T1'], [ids['S2']]).get('saved'))


if __name__ == '__main__':
    unittest.main()
