"""A to-do held for the next work morning (deliver_after) is there for a connected AI whenever the dashboard shows it: the
hold is only about notifications. The life of a to-do an AI made on a Sunday evening. Made-up data, a pinned clock."""
import datetime as dt
import json

import machine.delivery.deliver as deliver
from machine import ai_events
from seams import patch_everywhere
from test_ai_access import Base
import timeutil

SUNDAY = dt.datetime(2026, 12, 6, 19, 30, tzinfo=dt.timezone.utc)
MONDAY = '2026-12-07T07:30:00+00:00'  # 08:30 in the owner's zone


class Held(Base):
    def setUp(self):
        kept = timeutil.PINNED
        self.addCleanup(lambda: setattr(timeutil, 'PINNED', kept))
        timeutil.pin(SUNDAY)
        super().setUp()
        with self.db() as db:  # the two that Base made have been told of
            db.execute("UPDATE deliveries SET status='sent'")
        self.bearer = self.signed_in('draft')[1]['access_token']

    def make(self, text='Call Sam about the contract'):
        error, made = self.tool(self.bearer, 'create_todo', text=text, area='work')
        self.assertFalse(error, made)
        return made['id']

    def hold(self):
        """The delivery rounds that find every waiting to-do and hold the work ones for Monday; nothing goes out."""
        config = {**self.app.config, 'telegram_target': '1'}
        with patch_everywhere(deliver, 'telegram', return_value={'messageId': 'm1'}) as sent:
            for _ in range(6):
                deliver.deliver_one(self.store, config, edit_cards=False)
        return sent

    def held(self, text='Call Sam about the contract'):
        sid = self.make(text)
        self.hold()
        self.assertEqual(self.column(sid, 'deliver_after'), MONDAY)
        return sid

    def column(self, sid, name):
        with self.db() as db:
            return db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()[name]

    def move(self, sid, **columns):
        with self.db() as db:
            for name, value in columns.items():
                db.execute(f'UPDATE suggestions SET {name}=? WHERE id=?', (value, sid))

    def on_dashboard(self, sid):
        return sid in [c['id'] for c in self.store.snapshot(self.app.config['accounts'], connectors=False)['suggestions']]

    def listed(self, status='open', bearer=None):
        error, found = self.tool(bearer or self.bearer, 'list_todos', status=status)
        self.assertFalse(error, found)
        return [t['id'] for t in found['todos']]

    def there(self, sid, status='open', context=True):
        """On the dashboard, and for the AI in the same list, whole, and open to a note."""
        self.assertTrue(self.on_dashboard(sid))
        self.assertIn(sid, self.listed(status))
        error, got = self.tool(self.bearer, 'get_todo', id=sid)
        self.assertFalse(error, got)
        if context:
            error, said = self.tool(self.bearer, 'add_todo_context', id=sid, text='Sam prefers mornings')
            self.assertFalse(error, said)

    def dismissed(self, sid):
        error, said = self.tool(self.bearer, 'dismiss_todo', id=sid)
        self.assertFalse(error, said)
        self.assertEqual(self.column(sid, 'status'), 'rejected')
        self.assertNotIn(sid, self.listed())
        self.assertEqual(self.tool(self.bearer, 'get_todo', id=sid), (True, 'No such to-do here'))

    def test_just_made(self):
        sid = self.make()
        self.assertIsNone(self.column(sid, 'deliver_after'))
        self.there(sid)
        self.dismissed(sid)

    def test_held_for_monday(self):
        sid = self.held()
        self.there(sid)
        self.dismissed(sid)

    def test_being_prepared_ahead(self):
        sid = self.held()
        self.move(sid, status='accepted', early=1)
        self.there(sid)

    def test_ready(self):
        sid = self.held()
        self.move(sid, status='prepared', early=1, outcome=json.dumps({'state': 'needs_you', 'needs': 'read it'}))
        self.there(sid)
        self.dismissed(sid)

    def test_snoozed(self):
        sid = self.held()
        error, said = self.tool(self.bearer, 'snooze_todo', id=sid, until='2026-12-09')
        self.assertFalse(error, said)
        self.assertNotIn(sid, self.listed())
        self.there(sid, 'snoozed', context=False)
        self.dismissed(sid)

    def test_done(self):
        sid = self.held()
        error, said = self.tool(self.bearer, 'mark_done', id=sid)
        self.assertFalse(error, said)
        self.assertNotIn(sid, self.listed())
        self.there(sid, 'done', context=False)

    def test_one_the_machine_made_itself(self):
        sid = self.store.suggest('w:held', 'Answer the client', 'They asked.', [1], when='now', work=True)['id']
        self.assertEqual(self.column(sid, 'deliver_after'), MONDAY)
        self.there(sid)

    def test_the_hold_still_keeps_notifications_for_monday(self):
        sid = self.make()
        self.assertFalse(self.hold().called)
        timeutil.pin(dt.datetime(2026, 12, 7, 7, 31, tzinfo=dt.timezone.utc))
        self.assertTrue(self.hold().called)
        self.assertEqual(self.column(sid, 'deliver_after'), MONDAY)

    def test_a_to_do_event_waits_for_monday_too(self):
        sid = self.store.suggest('w:held', 'Answer the client', 'They asked.', [1], when='now', work=True)['id']
        with self.db() as db:
            connection = dict(db.execute("SELECT * FROM ai_connections").fetchone())
            told = lambda at: [x[3] for x in ai_events.todos_created(self.app, db, connection, {}, SUNDAY - dt.timedelta(hours=1), at)]
            self.assertNotIn(sid, told(SUNDAY + dt.timedelta(hours=1)))
            self.assertIn(sid, told(dt.datetime(2026, 12, 7, 7, 31, tzinfo=dt.timezone.utc)))

    def test_a_held_one_outside_the_area_or_dismissed_stays_away(self):
        sid = self.held()
        personal = self.signed_in('draft', area='personal')[1]['access_token']
        self.assertNotIn(sid, self.listed(bearer=personal))
        for name, args in (('get_todo', {}), ('add_todo_context', {'text': 'x'}), ('dismiss_todo', {})):
            self.assertEqual(self.tool(personal, name, id=sid, **args), (True, 'No such to-do here'), name)
        self.move(sid, status='rejected')
        for status in ('open', 'snoozed', 'done'):
            self.assertNotIn(sid, self.listed(status))
        self.assertEqual(self.tool(self.bearer, 'add_todo_context', id=sid, text='x'), (True, 'No such to-do here'))
