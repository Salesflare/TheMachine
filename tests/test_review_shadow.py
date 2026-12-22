"""The shadow review (machine/app/review_shadow.py): OpenClaw's answer to what our own engine reviewed is counted and never saved."""
import datetime as dt
import json
import time
import unittest
from unittest import mock

import test_engine_reviews
from machine import main
from machine.store import review_shadow
from test_own_loop import FakeModel, calls

ANSWER = {'todos': [{'title': 'Order the chairs', 'body': 'Dana needs fourteen.', 'event_ids': [1]}], 'facts': [{'text': 'Dana likes chairs', 'event_ids': [1]}],
          'promises': [{'direction': 'mine', 'event_id': 1, 'what': 'chairs'}]}


class Shadow(test_engine_reviews.Reviews):
    def reviewed(self, answer=ANSWER, **config):
        """Our engine reviews one mail and makes nothing of it; the shadow is asked too. (app, what the shadow was asked)."""
        finish = lambda handler, body: [calls('finish_analysis', 2, analysis_id=test_engine_reviews.claimed(body)['analysis_id'], summary='Nothing', reviewed_ids=[1])]
        app, asked = self.machine(FakeModel([calls('begin_analysis', 1, account_ids=['work'], limit=120)], finish), **config), []
        app.config['accounts'][0].update(boundary='work:Acme', email='robin@acme.example')

        def run(config, text, *args, **more):
            asked.append((config.get('own_loop'), more.get('purpose'), text))
            if isinstance(answer, Exception):
                raise answer
            return json.dumps(answer)
        with mock.patch('model_service.run', run):
            self.assertEqual(self.review(app), 'ok')
            for _ in range(100):
                if asked and (isinstance(answer, Exception) or self.rows(app, "SELECT 1 FROM sqlite_master WHERE name='review_shadow'")):
                    break
                time.sleep(0.02)
            time.sleep(0.1)
        return app, asked

    def test_it_saves_nothing(self):
        app, asked = self.reviewed(review_shadow=True)
        self.assertEqual([a[:2] for a in asked], [(False, 'review_shadow')])  # the way it goes today, never our engine
        self.assertIn('fourteen chairs', asked[0][2])
        for table in ('suggestions', 'facts', 'promises'):
            self.assertEqual(self.rows(app, f'SELECT count(*) FROM {table}'), [(0,)], table)
        self.assertEqual(self.rows(app, 'SELECT event_id,outcome,item FROM review_shadow'), [(1, 'todo', 0)])
        with app.store.connect() as db:
            day = review_shadow.day(db, main.now()[:10])
        self.assertEqual((day['messages'], day['todos'], day['shadowed'], day['shadow_todos'], day['unmet']), (1, 0, 1, 1, 1))

    def test_off_by_default_and_a_failure_changes_nothing(self):
        self.assertEqual(self.reviewed()[1], [])
        self.assertEqual(self.reviewed(OSError('no'), review_shadow=True)[1][0][0], False)

    def test_met_by_a_to_do_of_ours_on_any_of_its_messages(self):
        app = self.machine(FakeModel())
        app.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'two', 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': 'Chairs', 'body': 'And a table', 'metadata': {}, 'deleted': False}])
        app.store.suggest('ours', 'Chairs and a table', 'Dana', [2], 'digest', '08:30')
        with app.store.connect() as db:
            review_shadow.keep(db, 'run', review_shadow.outcomes({'todos': [{'event_ids': [1, 2]}, 'broken'], 'handled': {}}, [1, 2]), main.now())
            self.assertEqual(review_shadow.day(db, main.now()[:10])['unmet'], 0)

    def test_the_night_counts_and_forgets(self):
        app = self.machine(FakeModel())
        now = dt.datetime.now(dt.timezone.utc)
        with app.store.connect() as db:
            for run, days in (('old', 31), ('new', 1)):
                review_shadow.keep(db, run, {1: ('todo', 0)}, (now - dt.timedelta(days=days)).isoformat())
            with self.assertLogs('personal-assistant', 'INFO') as said:
                review_shadow.nightly(db, now)
            self.assertEqual([r[0] for r in db.execute('SELECT run_id FROM review_shadow')], ['new'])
        self.assertIn('shadow_todos=1 unmet=1', said.output[0])
        self.assertNotIn('chairs', said.output[0].lower())


for name in [n for n in dir(test_engine_reviews.Reviews) if n.startswith('test_')]:
    setattr(Shadow, name, None)  # those run in their own file
del test_engine_reviews.Reviews


if __name__ == '__main__':
    unittest.main()
