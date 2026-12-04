"""A connected AI's Mark done (mark_done, docs/ai-connections.md): Read & edit only, in the connection's area, on open
to-dos that aren't mid-run, through the owner's own decide path with the AI's own source, a daily limit per
connection, and Undo in Activity that reopens the to-do."""
import unittest
from unittest.mock import patch

import ai_access
from machine.store import decision_rows
from test_ai_access import Base, a


class MarkDone(Base):
    def cid(self):
        with self.db() as db:
            return db.execute('SELECT id FROM ai_connections ORDER BY created_at DESC, rowid DESC LIMIT 1').fetchone()[0]

    def status(self, card):
        with self.db() as db:
            return db.execute('SELECT status FROM suggestions WHERE id=?', (card,)).fetchone()[0]

    def lines(self):
        with self.db() as db:
            return a.activity_log.page(db, self.app.config, kind='ai')['items']

    def line(self):
        return self.lines()[0]

    def chat_events(self, card):
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            items = self.app.card_chat(card, None)['items']
        return [i['text'] for i in items if i['kind'] == 'event']

    def test_read_access_is_refused_and_logged(self):
        _, tokens = self.signed_in('read')
        error, text = self.tool(tokens['access_token'], 'mark_done', id=self.work_card)
        self.assertTrue(error)
        self.assertIn('can only read', text)
        self.assertEqual(self.activity()[-1]['tool'], 'mark_done')
        self.assertEqual(self.activity()[-1]['outcome'], 'refused')
        self.assertEqual(self.status(self.work_card), 'pending')

    def test_marks_it_done_as_the_dashboard_does_with_the_ais_name_and_undo_reopens_it(self):
        _, tokens = self.signed_in('draft')
        error, out = self.tool(tokens['access_token'], 'mark_done', id=self.work_card, note='Sent it this morning')
        self.assertFalse(error, out)
        self.assertEqual((out['id'], out['status']), (self.work_card, 'done'))
        self.assertEqual(self.status(self.work_card), 'completed')
        cid = self.cid()
        with self.db() as db:
            row = db.execute('SELECT * FROM decisions WHERE suggestion_id=? AND choice=?', (self.work_card, 'complete')).fetchone()
        self.assertEqual((row['source'], row['actor'], row['surface'], row['feedback']),
                         ('ai:' + cid, 'ai:' + cid, 'connected_ai', 'Sent it this morning'))
        self.assertIn('Marked done from Claude: Sent it this morning', self.chat_events(self.work_card))
        self.assertFalse([t for t in self.chat_events(self.work_card) if t.startswith('You')])
        line = self.line()
        # list_todos has it with the done ones now
        done = self.tool(tokens['access_token'], 'list_todos', status='done')[1]
        self.assertIn(self.work_card, [t['id'] for t in done['todos']])
        self.assertEqual((line['what'], line['todo']['id'], line['undo']['action']), ('Marked a to-do done', self.work_card, 'ai_undo'))
        self.assertEqual(self.app.action('ai_undo', {'id': line['undo']['id']}, owner_dashboard=True), {'undone': True})
        self.assertEqual(self.status(self.work_card), 'pending')
        undone = next(x for x in self.lines() if x['id'] == line['id'])
        self.assertEqual((undone['outcome'], undone['status']), ('undone', 'Undone'))
        with self.assertRaises(ValueError):
            self.app.action('ai_undo', {'id': line['undo']['id']}, owner_dashboard=True)  # once only

    def test_undo_never_overwrites_a_newer_choice(self):
        _, tokens = self.signed_in('draft')
        self.tool(tokens['access_token'], 'mark_done', id=self.work_card)
        undo = self.line()['undo']['id']
        self.store.decide(self.work_card, 'reopen', '', 'owner-reopen', 'dashboard')
        self.store.decide(self.work_card, 'complete', '', 'owner-done', 'dashboard')
        with self.assertRaises(ValueError) as said:
            self.app.action('ai_undo', {'id': undo}, owner_dashboard=True)
        self.assertIn('changed again', str(said.exception))
        self.assertEqual(self.status(self.work_card), 'completed')
        self.assertIn('undo', self.line())  # still there: nothing was taken back

    def test_only_in_its_area(self):
        _, tokens = self.signed_in('draft', area='work')
        error, text = self.tool(tokens['access_token'], 'mark_done', id=self.home_card)
        self.assertTrue(error)
        self.assertEqual(text, 'No such to-do here')
        self.assertEqual(self.activity()[-1]['outcome'], 'refused')
        self.assertEqual(self.status(self.home_card), 'pending')
        error, unknown = self.tool(tokens['access_token'], 'mark_done', id='0' * 16)
        self.assertEqual((error, unknown), (True, 'No such to-do here'))
        self.assertFalse(self.tool(tokens['access_token'], 'mark_done', id=self.work_card)[0])

    def test_a_done_or_dismissed_one_is_refused(self):
        _, tokens = self.signed_in('draft')
        self.store.decide(self.work_card, 'complete', '', 'owner-done', 'dashboard')
        error, text = self.tool(tokens['access_token'], 'mark_done', id=self.work_card)
        self.assertEqual((error, text), (True, 'That to-do is done already'))
        self.store.decide(self.home_card, 'reject', '', 'owner-no', 'dashboard')
        self.assertTrue(self.tool(tokens['access_token'], 'mark_done', id=self.home_card)[0])
        with self.db() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE source LIKE 'ai:%'").fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM ai_writes').fetchone()[0], 0)

    def test_one_mid_run_is_refused(self):
        _, tokens = self.signed_in('draft')
        with self.db() as db:  # Do it pressed: The Machine is preparing it
            db.execute("UPDATE suggestions SET status='accepted' WHERE id=?", (self.work_card,))
        error, text = self.tool(tokens['access_token'], 'mark_done', id=self.work_card)
        self.assertTrue(error)
        self.assertIn('working on that to-do', text)
        self.assertEqual(self.status(self.work_card), 'accepted')
        with self.db() as db:  # ready, with its confirmed step being sent right now
            db.execute("UPDATE suggestions SET status='prepared' WHERE id=?", (self.work_card,))
        with patch('machine.app.action_runs.active_work', return_value={'action_jobs': [{'suggestion_id': self.work_card}]}):
            self.assertTrue(self.tool(tokens['access_token'], 'mark_done', id=self.work_card)[0])
        self.assertEqual(self.status(self.work_card), 'prepared')

    def test_a_daily_limit_per_connection(self):
        _, tokens = self.signed_in('draft')
        with patch.object(ai_access, 'DONES_PER_DAY', 1):
            self.assertFalse(self.tool(tokens['access_token'], 'mark_done', id=self.work_card)[0])
            error, text = self.tool(tokens['access_token'], 'mark_done', id=self.home_card)
        self.assertTrue(error)
        self.assertIn('marked 1 to-dos done', text)
        self.assertEqual(self.activity()[-1]['detail'], 'Refused: too many to-dos marked done today')
        self.assertEqual(self.status(self.home_card), 'pending')
        _, other = self.signed_in('draft')  # another connection has its own
        with patch.object(ai_access, 'DONES_PER_DAY', 1):
            self.assertFalse(self.tool(other['access_token'], 'mark_done', id=self.home_card)[0])

    def test_applies_at_once_with_messages_on(self):
        _, tokens = self.signed_in('draft')
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1')
        self.assertFalse(self.tool(tokens['access_token'], 'mark_done', id=self.work_card)[0])
        self.assertEqual(self.status(self.work_card), 'completed')

    def test_listed_as_a_change_with_undo(self):
        tool = {t['name']: t for t in ai_access.tool_list()}['mark_done']
        self.assertEqual((tool['annotations']['destructiveHint'], tool['annotations']['readOnlyHint']), (True, False))
        self.assertIn('ask the owner which one', tool['description'])
        self.assertIn('Needs Read & edit access', tool['description'])

    def test_its_row_is_never_the_owners_own(self):
        """decide_action takes the AI's id only from code: a request can't pass it, and it closes nothing else."""
        with self.assertRaises(ValueError):
            self.app.decide_action('decide', {'suggestion_id': self.work_card, 'choice': 'reject', 'decision_id': 'x'}, ai='aic_1')
        with self.assertRaises(ValueError):  # not from the owner's dashboard or Telegram: refused, as before
            self.app.action('decide', {'suggestion_id': self.work_card, 'choice': 'complete', 'decision_id': 'ai-done:x', 'ai': 'aic_1'})
        self.assertEqual(self.status(self.work_card), 'pending')
        self.assertEqual(decision_rows.named('ai:aic_1', 'ai-done:x'), ('ai:aic_1', 'connected_ai'))


if __name__ == '__main__':
    unittest.main()
