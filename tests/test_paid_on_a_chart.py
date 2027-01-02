"""What was paid, asked in Chat and then put on a chart: the real add_up_payments (machine/app/ai_spending.py) behind the real chart
(machine/app/answer_parts.py). Made-up payments, and a stand-in for the model."""
import json
import re
import unittest

from test_ai_purchases import load
from test_ai_spending import ago, charged
import test_answer_parts


def load_tests(_loader, _tests, _pattern):
    return unittest.TestSuite(PaidChart(name) for name in PaidChart.__dict__ if name.startswith('test_'))


class PaidChart(test_answer_parts.Parts):
    def setUp(self):
        super().setUp()
        self.app.config.update(admin=True, owner_name='Pat Owner')
        self.picks = 0
        load(self.app, [*(charged('work', d, 'Nimbulo', 'Cloud servers', t) for d, t in ((95, '40.00'), (65, '41.50'), (35, '43.00'), (5, '44.25'))),
                        *(charged('work', d, 'Rackline', 'Dedicated machine', '19.90') for d in (66, 36, 6)),
                        *(charged('work', d, 'Streamo', 'Family', '15.00') for d in (65, 35, 5))])

    def model(self, config, prompt):
        if not prompt.startswith('Someone asks what they paid for'):
            return super().model(config, prompt)
        self.picks += 1
        return json.dumps({'yes': [int(n) for n, line in re.findall(r'(?m)^(\d+)\. (.*)$', prompt) if 'servers' in line or 'machine' in line], 'maybe': []})

    def ask(self):
        self.say('What did I pay for hosting?', {'is': 'question', 'calls': [{'tool': 'add_up_payments', 'args': {'about': 'hosting', 'after': ago(120)}}]}, {'answer': 'EUR 228.45 in four months.'})
        self.prompts.clear()

    def chart(self, *rows):
        self.say('Put them on a chart', {'is': 'question', 'answer': 'There it is.', 'part': {'kind': 'chart', 'title': 'Hosting', 'rows': [{'from': r} for r in rows]}})
        self.assertEqual((len(self.prompts), self.picks), (1, 1), 'the next turn looked again')
        return self.part()['rows']

    def given(self, pattern):
        return sorted(set(re.findall(pattern, self.prompts[0])))

    def test_by_month_from_the_answer_before(self):
        self.ask()
        self.say('Is that a lot?', {'is': 'question', 'answer': 'Not for two companies.'})
        months = self.given(r'pay:\d{4}-\d\d')
        self.prompts.clear()
        rows = self.chart(*months)
        self.assertEqual(len(rows), len(months))
        self.assertAlmostEqual(sum(r['value'] for r in rows), 228.45)

    def test_by_company_from_the_same_answer(self):
        self.ask()
        self.say('Is that a lot?', {'is': 'question', 'answer': 'Not for two companies.'})
        companies = self.given(r'pay:supplier:[\w-]+')
        self.prompts.clear()
        rows = self.chart(*companies)
        self.assertEqual({r['name']: r['value'] for r in rows}, {'Nimbulo': 168.75, 'Rackline': 59.7})
