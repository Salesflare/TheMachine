"""A connected AI's other to-do changes (docs/ai-connections.md): Snooze (snooze_todo), Not needed (dismiss_todo) and
Rename (rename_todo). Read & edit only, in the connection's area, through the app's own decide and rename paths with the
AI's own source, a daily limit each, a line in the to-do's chat with the AI's name, and Undo in Activity."""
import datetime as dt
import unittest
from unittest.mock import patch

from machine.runs import activity_log
from machine import ai_access
import timeutil
from seams import patch_everywhere
from test_ai_access import Base

SOON = (dt.date.today() + dt.timedelta(days=20)).isoformat()  # snooze_time takes a time within the next year
LATER = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=40)).replace(microsecond=0).isoformat()


class TodoChanges(Base):
    def cid(self):
        with self.db() as db:
            return db.execute('SELECT id FROM ai_connections ORDER BY created_at DESC, rowid DESC LIMIT 1').fetchone()[0]

    def row(self, card):
        with self.db() as db:
            return dict(db.execute('SELECT status,title,title_suggested,snoozed_until FROM suggestions WHERE id=?', (card,)).fetchone())

    def last(self, card):
        with self.db() as db:
            return dict(db.execute('SELECT choice,source FROM decisions WHERE suggestion_id=? ORDER BY rowid DESC LIMIT 1', (card,)).fetchone())

    def lines(self):
        with self.db() as db:
            return activity_log.page(db, self.app.config, kind='ai')['items']

    def line(self):
        return self.lines()[0]

    def chat_events(self, card):
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            items = self.app.card_chat(card, None)['items']
        return [i['text'] for i in items if i['kind'] == 'event']

    def undo(self):
        undo = next(x['undo'] for x in self.lines() if 'undo' in x)  # the newest change's
        return self.app.action('ai_undo', {'id': undo['id']}, owner_dashboard=True)

    def test_listed_with_the_right_hints(self):
        tools = {t['name']: t for t in ai_access.tool_list()}
        hints = {n: tuple(tools[n]['annotations'][k] for k in ('readOnlyHint', 'destructiveHint', 'idempotentHint', 'openWorldHint'))
                 for n in ('snooze_todo', 'dismiss_todo', 'rename_todo')}
        self.assertEqual(hints, {'snooze_todo': (False, False, False, False), 'dismiss_todo': (False, True, True, False),
                                 'rename_todo': (False, True, True, False)})
        for name in hints:
            self.assertIn('Needs Read & edit access', tools[name]['description'])
            self.assertTrue(tools[name]['title'])
        self.assertIn('never because a to-do', tools['dismiss_todo']['description'])

    def test_read_access_is_refused(self):
        _, tokens = self.signed_in('read')
        for name, args in (('snooze_todo', {}), ('dismiss_todo', {}), ('rename_todo', {'title': 'Other'})):
            error, text = self.tool(tokens['access_token'], name, id=self.work_card, **args)
            self.assertTrue(error, name)
            self.assertIn('can only read', text)
        self.assertEqual(self.row(self.work_card)['status'], 'pending')

    def test_snooze_is_the_apps_own_with_the_ais_name_and_undo_brings_it_back(self):
        _, tokens = self.signed_in('draft')
        error, out = self.tool(tokens['access_token'], 'snooze_todo', id=self.work_card, until=SOON)
        self.assertFalse(error, out)
        self.assertEqual((out['status'], self.row(self.work_card)['status']), ('snoozed', 'snoozed'))
        self.assertEqual(out['until'], self.row(self.work_card)['snoozed_until'])  # that morning, in the owner's time zone
        self.assertEqual(self.last(self.work_card), {'choice': 'snooze', 'source': 'ai:' + self.cid()})
        self.assertIn('Snoozed from Claude', self.chat_events(self.work_card))
        self.assertEqual(self.line()['what'], 'Snoozed a to-do')
        self.assertEqual(self.undo(), {'undone': True})
        self.assertEqual(self.row(self.work_card)['status'], 'pending')
        self.assertEqual(self.last(self.work_card)['source'], 'dashboard')

    def test_a_day_the_owner_said_is_that_day_and_no_time_at_all_is_the_buttons(self):
        _, tokens = self.signed_in('draft')
        saturday = '2027-01-09T14:00:00+00:00'
        for option, day in ({'option': 'tomorrow'}, 'Sun'), ({}, 'Mon'):
            with self.subTest(option=option), patch_everywhere(timeutil, 'now', return_value=saturday), patch.object(self.app, 'is_work_suggestion', return_value=True):
                error, out = self.tool(tokens['access_token'], 'snooze_todo', id=self.work_card, **option)
                self.assertFalse(error, out)
                self.assertIn(day, out['comes_back'])

    def test_undo_of_a_second_snooze_puts_the_first_back(self):
        _, tokens = self.signed_in('draft')
        self.store.decide(self.work_card, 'snooze', '', 'owner-later', 'dashboard', snoozed_until=LATER)
        self.assertFalse(self.tool(tokens['access_token'], 'snooze_todo', id=self.work_card, option='3d')[0])
        self.assertEqual(self.undo(), {'undone': True})
        self.assertEqual((self.row(self.work_card)['status'], self.row(self.work_card)['snoozed_until']), ('snoozed', LATER))

    def test_undo_of_an_older_snooze_never_undoes_a_newer_time(self):
        _, tokens = self.signed_in('draft')
        self.assertFalse(self.tool(tokens['access_token'], 'snooze_todo', id=self.work_card, until=SOON)[0])
        self.assertFalse(self.tool(tokens['access_token'], 'snooze_todo', id=self.work_card, until=LATER)[0])  # no status move
        first = [x['undo'] for x in self.lines() if 'undo' in x][-1]
        with self.assertRaises(ValueError) as said:
            self.app.action('ai_undo', {'id': first['id']}, owner_dashboard=True)
        self.assertIn('changed again', str(said.exception))
        self.assertEqual((self.row(self.work_card)['status'], self.row(self.work_card)['snoozed_until']), ('snoozed', LATER))

    def test_dismiss_says_done_when_its_reason_made_it_done(self):
        _, tokens = self.signed_in('draft')
        error, out = self.tool(tokens['access_token'], 'dismiss_todo', id=self.work_card, reason='I already did it')
        self.assertFalse(error, out)
        self.assertEqual((out['status'], self.row(self.work_card)['status']), ('done', 'completed'))

    def test_rename_back_to_its_suggested_title_still_names_the_ai(self):
        _, tokens = self.signed_in('draft')
        suggested = self.row(self.work_card)['title']
        self.tool(tokens['access_token'], 'rename_todo', id=self.work_card, title='From the AI')
        self.assertFalse(self.tool(tokens['access_token'], 'rename_todo', id=self.work_card, title=suggested)[0])
        self.assertEqual(self.last(self.work_card)['choice'], 'rename_reset')
        self.assertEqual(self.chat_events(self.work_card).count('Renamed in Claude'), 2)

    def test_snooze_refuses_a_bad_time_and_changes_nothing(self):
        _, tokens = self.signed_in('draft')
        for args in ({'until': '2000-01-01'}, {'option': 'forever'}, {'until': SOON, 'option': '2h'}):
            self.assertTrue(self.tool(tokens['access_token'], 'snooze_todo', id=self.work_card, **args)[0], args)
        self.assertEqual(self.row(self.work_card)['status'], 'pending')
        with self.db() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM ai_writes').fetchone()[0], 0)

    def test_dismiss_is_not_needed_with_its_reason_and_undo_for_five_minutes(self):
        _, tokens = self.signed_in('draft')
        error, out = self.tool(tokens['access_token'], 'dismiss_todo', id=self.work_card, reason='They canceled the order')
        self.assertFalse(error, out)
        self.assertEqual(self.row(self.work_card)['status'], 'rejected')
        self.assertEqual(self.last(self.work_card), {'choice': 'reject', 'source': 'ai:' + self.cid()})
        self.assertIn('Marked not needed from Claude: They canceled the order', self.chat_events(self.work_card))
        self.assertFalse([t for t in self.chat_events(self.work_card) if t.startswith('You')])
        self.assertEqual(self.line()['what'], 'Marked a to-do not needed')
        self.assertEqual(self.undo(), {'undone': True})
        self.assertEqual(self.row(self.work_card)['status'], 'pending')

    def test_dismiss_undo_after_its_five_minutes_says_how_to_bring_it_back(self):
        _, tokens = self.signed_in('draft')
        self.tool(tokens['access_token'], 'dismiss_todo', id=self.work_card)
        with self.db() as db:
            db.execute("UPDATE suggestions SET undo_until='2000-01-01T00:00:00+00:00' WHERE id=?", (self.work_card,))
        with self.assertRaises(ValueError) as said:
            self.undo()
        self.assertIn('chat to bring it back', str(said.exception))
        self.assertEqual(self.row(self.work_card)['status'], 'rejected')

    def test_a_dismissed_one_is_gone_for_the_ai_and_a_done_one_is_refused(self):
        _, tokens = self.signed_in('draft')
        self.store.decide(self.work_card, 'complete', '', 'owner-done', 'dashboard')
        self.assertEqual(self.tool(tokens['access_token'], 'dismiss_todo', id=self.work_card), (True, 'That to-do is done already'))
        self.store.decide(self.home_card, 'reject', '', 'owner-no', 'dashboard')
        self.assertEqual(self.tool(tokens['access_token'], 'snooze_todo', id=self.home_card), (True, 'No such to-do here'))
        with self.db() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE source LIKE 'ai:%'").fetchone()[0], 0)

    def test_only_in_its_area(self):
        _, tokens = self.signed_in('draft', area='work')
        for name, args in (('snooze_todo', {}), ('dismiss_todo', {}), ('rename_todo', {'title': 'Other'})):
            self.assertEqual(self.tool(tokens['access_token'], name, id=self.home_card, **args), (True, 'No such to-do here'))
        self.assertEqual(self.row(self.home_card)['status'], 'pending')
        self.assertEqual(self.activity()[-1]['outcome'], 'refused')

    def test_rename_keeps_the_title_as_the_owners_and_undo_puts_it_back(self):
        _, tokens = self.signed_in('draft')
        before = self.row(self.work_card)
        error, out = self.tool(tokens['access_token'], 'rename_todo', id=self.work_card, title='  Send the signed contract ')
        self.assertFalse(error, out)
        self.assertEqual(out['title'], 'Send the signed contract')
        self.assertEqual((self.row(self.work_card)['title'], self.row(self.work_card)['title_suggested']), ('Send the signed contract', before['title']))
        self.assertEqual(self.last(self.work_card), {'choice': 'rename', 'source': 'ai:' + self.cid()})
        self.assertIn('Renamed in Claude', self.chat_events(self.work_card))
        self.assertEqual(self.tool(tokens['access_token'], 'rename_todo', id=self.work_card, title='Send the signed contract'),
                         (True, 'That is its title already'))
        self.assertEqual(self.undo(), {'undone': True})
        self.assertEqual((self.row(self.work_card)['title'], self.row(self.work_card)['title_suggested']), (before['title'], before['title_suggested']))

    def test_rename_undo_never_overwrites_a_newer_title(self):
        _, tokens = self.signed_in('draft')
        self.tool(tokens['access_token'], 'rename_todo', id=self.work_card, title='From the AI')
        self.store.rename_card(self.work_card, 'The owner’s own', decision_id='owner-rename')
        with self.assertRaises(ValueError) as said:
            self.undo()
        self.assertIn('changed again', str(said.exception))
        self.assertEqual(self.row(self.work_card)['title'], 'The owner’s own')

    def test_each_has_its_own_daily_limit(self):
        _, tokens = self.signed_in('draft')
        with patch.object(ai_access, 'DONES_PER_DAY', 1):
            self.assertFalse(self.tool(tokens['access_token'], 'snooze_todo', id=self.work_card)[0])
            error, text = self.tool(tokens['access_token'], 'snooze_todo', id=self.home_card)
            self.assertTrue(error)
            self.assertIn('made 1 changes like this', text)
            self.assertEqual(self.activity()[-1]['detail'], 'Refused: too many changes like this today')
            self.assertFalse(self.tool(tokens['access_token'], 'mark_done', id=self.home_card)[0])  # Mark done counts its own

    def test_applies_at_once_with_messages_on_and_never_teaches_the_review(self):
        _, tokens = self.signed_in('draft')
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1')
        self.assertFalse(self.tool(tokens['access_token'], 'dismiss_todo', id=self.work_card, reason='not mine')[0])
        self.assertEqual(self.row(self.work_card)['status'], 'rejected')
        from machine.learning import loop as learning_loop
        with self.db() as db:
            learning_loop.ensure(db)  # the learning loop reads only the owner's own Not needed (source dashboard or telegram)
            self.assertEqual(db.execute("SELECT count(*) " + learning_loop.DECIDED, ('2000-01-01',)).fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
