"""The daily activity counts for the hosted health report (machine/runs/activity.py): plain integers per local day, the last 7 days,
counted from the owner's presses, the outbox and the dashboard's own moments. Never a title, name, address or id."""
import datetime as dt, importlib.util, json, sqlite3, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo

spec = importlib.util.spec_from_file_location('activity_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from machine.runs import activity
from seams import patch_everywhere  # noqa: E402

TZ = ZoneInfo('America/New_York')
NOW = '2026-10-29T15:00:00+00:00'  # 11:00 in New York


class Activity(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        with self.store.connect() as db:
            for n, status in enumerate(('pending', 'prepared', 'completed', 'snoozed')):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,?,?)",
                           (f'{n:016x}', f'k{n}', 'Reply to Sam Example', 'Private body', '[]', '[]', status, NOW))

    def decide(self, db, choice, at, source='dashboard'):
        db.execute('INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,?,?,?,?)',
                   (a.uuid.uuid4().hex, '0' * 16, choice, 'secret words', source, at))

    def job(self, db, kind, status, at):
        db.execute('INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) '
                   'VALUES(?,?,?,?,?,?,?,?,?,?)', (a.uuid.uuid4().hex, '0' * 16, a.uuid.uuid4().hex,
                                                   json.dumps({'kind': kind, 'to': ['sam@example.com'], 'subject': 'Hi'}), status, at, at, 'x', 'dashboard', ''))

    def test_presses_and_outbox_count_per_local_day(self):
        with self.store.connect() as db:
            self.decide(db, 'accept', '2026-10-29T14:00:00+00:00')
            self.decide(db, 'accept', '2026-10-29T03:00:00+00:00')  # 23:00 on the 28th in New York
            self.decide(db, 'prepare_next', '2026-10-29T14:01:00+00:00')
            self.decide(db, 'send', '2026-10-29T14:02:00+00:00')
            self.decide(db, 'complete', '2026-10-29T14:03:00+00:00', source='telegram')
            self.decide(db, 'reject', '2026-10-29T14:04:00+00:00')
            self.decide(db, 'snooze', '2026-10-29T14:05:00+00:00')
            self.decide(db, 'other', '2026-10-29T14:06:00+00:00')
            self.decide(db, 'other', '2026-10-29T14:06:00+00:00', source='fleet')  # not the owner's press
            self.decide(db, 'accept', '2026-10-10T14:00:00+00:00')  # older than the week
            self.job(db, 'email', 'sent', '2026-10-29T14:10:00+00:00')
            self.job(db, 'whatsapp', 'sent', '2026-10-27T14:10:00+00:00')
            self.job(db, 'email', 'queued', '2026-10-29T14:10:00+00:00')  # not delivered
            self.job(db, 'merge', 'sent', '2026-10-29T14:10:00+00:00')  # not a message
            report = activity.report(db, TZ, NOW)
        days = {d['day']: d for d in report['days']}
        self.assertEqual(list(days), [f'2026-10-{n}' for n in range(23, 30)])
        today = days['2026-10-29']
        self.assertEqual({k: today[k] for k in ('do_it', 'send', 'sent', 'done', 'dismissed', 'snoozed', 'chat')},
                         {'do_it': 2, 'send': 1, 'sent': 1, 'done': 1, 'dismissed': 1, 'snoozed': 1, 'chat': 1})
        self.assertEqual((days['2026-10-28']['do_it'], days['2026-10-27']['sent']), (1, 1))
        # Counts only: every value a plain integer, no content anywhere
        for day in report['days']:
            self.assertEqual(set(day), {'day', *activity.KINDS})
            self.assertTrue(all(type(v) is int for k, v in day.items() if k != 'day'))
        text = json.dumps(report)
        for secret in ('Sam', 'example.com', 'secret', 'Private', 'Hi', '0000000000000000'):
            self.assertNotIn(secret, text)

    def test_closed_by_itself_and_opened_again(self):
        """Only what The Machine closed on its own word, and of that only what the owner opened again, each on its own day."""
        from machine.store import decision_rows as rows
        itself, asked = (rows.MODEL, rows.AUTOMATIC), (rows.MODEL, 'chat')
        owner, teammate = (rows.OWNER, 'dashboard'), (rows.TEAMMATE, 'fleet')
        with self.store.connect() as db:
            def say(todo, choice, who, at):
                rows.write(db, a.uuid.uuid4().hex, f'{todo:016x}', choice, 'secret words', 'dashboard' if who is owner else 'assistant', at, who=who)
            say(0, 'complete', itself, '2026-10-27T14:00:00+00:00')
            say(0, 'undo', owner, '2026-10-29T14:00:00+00:00')          # closed too early
            say(0, 'complete', owner, '2026-10-29T14:01:00+00:00')
            say(0, 'reopen', owner, '2026-10-29T14:02:00+00:00')        # their own Done taken back
            say(1, 'complete', asked, '2026-10-28T14:00:00+00:00')      # they said so in the chat
            say(1, 'reopen', owner, '2026-10-28T14:05:00+00:00')
            say(2, 'reject', rows.BY_RULE, '2026-10-10T14:00:00+00:00')  # closed before the week, opened again in it
            say(2, 'reopen', owner, '2026-10-28T14:00:00+00:00')
            say(3, 'complete', teammate, '2026-10-29T14:00:00+00:00')
            report = activity.report(db, TZ, NOW)
        self.assertEqual({d['day'][-2:]: (d['closed_itself'], d['opened_again']) for d in report['days'] if d['closed_itself'] or d['opened_again']},
                         {'27': (1, 0), '28': (0, 1), '29': (0, 1)})
        self.assertNotIn('secret', json.dumps(report))

    def test_dashboard_moments_count_distinct(self):
        with patch_everywhere(a, 'now', return_value=NOW), patch_everywhere(a, 'local_tz', return_value=TZ):
            self.store.note_activity('dashboard')
            self.store.note_activity('dashboard')  # within the minute: no second write
            self.store._activity_at = 0
            self.store.note_activity('dashboard')  # the same to-dos and hour again: still distinct
            self.store.note_activity('visit')
            self.store.note_activity('visit')
            self.store.note_activity('opened', '0' * 16)
            self.store.note_activity('opened', '0' * 16)
            self.store.note_activity('opened', '../etc')  # not an id: ignored
        with self.store.connect() as db:
            today = activity.report(db, TZ, NOW)['days'][-1]
        # pending and prepared are on the list; completed and snoozed are not
        self.assertEqual({k: today[k] for k in ('shown', 'opened', 'visits', 'active_hours')},
                         {'shown': 2, 'opened': 1, 'visits': 2, 'active_hours': 1})

    def test_old_marks_are_dropped(self):
        with self.store.connect() as db:
            activity.note(db, 'opened', ['a'], '2026-10-01T12:00:00+00:00', TZ)
            activity.note(db, 'opened', ['b'], NOW, TZ)
            self.assertEqual([r[0] for r in db.execute('SELECT ref FROM activity_seen')], ['b'])

    def test_report_for_the_health_report(self):
        db = sqlite3.connect(self.store.path)
        try:
            report = a.activity_report(db, 'America/New_York', NOW)
            self.assertEqual(len(report['days']), 7)
            self.assertEqual(report['days'][-1]['day'], '2026-10-29')
            self.assertEqual(a.activity_report(db, 'Not/AZone', NOW)['days'][-1]['day'][:4], '2026')
        finally:
            db.close()

    def test_owner_dates_are_hours_only(self):
        with self.store.connect() as db:
            self.assertEqual(activity.report(db, TZ, NOW)['owner'], {'last_used_at': None, 'last_todo_handled_at': None})
            self.decide(db, 'complete', '2026-10-20T08:40:00+00:00', source='telegram')
            self.decide(db, 'other', '2026-10-22T09:59:00+00:00')  # a chat message: used, not handled
            self.decide(db, 'accept', '2026-10-28T10:00:00+00:00', source='handled')  # The Machine's, not the owner's
            self.decide(db, 'snooze', '2026-10-25T11:30:00+00:00', source='ai:c1')  # their connected AI
        with self.store.connect() as db:
            self.assertEqual(activity.report(db, TZ, NOW)['owner'], {'last_used_at': '2026-10-25T11:00:00+00:00',
                                                                      'last_todo_handled_at': '2026-10-25T11:00:00+00:00'})
            db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                       "VALUES('e1',?,'r1','r2','email','Private body','secret words','dashboard','2026-10-26T07:15:00+00:00')", ('0' * 16,))
            db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                       "VALUES('e2',?,'r2','r3','email','Private body','secret words','agent','2026-10-29T14:15:00+00:00')", ('0' * 16,))
            for n, source in enumerate(('alternative', 'elsewhere', 'fleet-review')):  # not the owner's own edit
                db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                           "VALUES(?,?,'r3','r4','email','Private body','secret words',?,'2026-10-29T14:20:00+00:00')", (f'x{n}', '0' * 16, source))
        with self.store.connect() as db:
            self.assertEqual(activity.report(db, TZ, NOW)['owner']['last_todo_handled_at'], '2026-10-26T07:00:00+00:00')
        with patch_everywhere(a, 'now', return_value='2026-10-29T14:59:00+00:00'):
            self.store.note_activity('visit')
        with patch_everywhere(a, 'now', return_value='2026-10-27T09:00:00+00:00'):
            self.store.note_activity('visit')  # an earlier time never moves it back
        with self.store.connect() as db:
            owner = activity.report(db, TZ, NOW)['owner']
        self.assertEqual(owner, {'last_used_at': '2026-10-29T14:00:00+00:00', 'last_todo_handled_at': '2026-10-26T07:00:00+00:00'})
        with self.store.connect() as db:
            db.execute("INSERT INTO ai_connections(id,name,kind,level,area,expires_at,created_at,used_at) "
                       "VALUES('c1','Sam Example','oauth','read','work','2027-01-01','2026-10-01','2026-10-29T14:59:59+00:00')")
            db.execute("UPDATE milestones SET at='2026-10-20T00:00:00+00:00' WHERE name=?", (activity.USED,))
            self.assertEqual(activity.report(db, TZ, NOW)['owner']['last_used_at'], '2026-10-29T14:00:00+00:00')
            text = json.dumps(activity.report(db, TZ, NOW)['owner'])
        for secret in ('Sam', 'secret', 'Private', 'c1', '0000000000000000'):
            self.assertNotIn(secret, text)

    def test_a_message_in_their_own_chat_is_a_use(self):
        app = object.__new__(a.App); app.store = self.store; app.config = {'accounts': []}
        with patch_everywhere(a, 'now', return_value='2026-10-29T13:45:00+00:00'):
            app.action('web_chat_said', {'message_id': 'm1', 'text': 'hello'})
        with self.store.connect() as db:
            self.assertEqual(activity.report(db, TZ, NOW)['owner'], {'last_used_at': '2026-10-29T13:00:00+00:00', 'last_todo_handled_at': None})

    def test_card_chat_counts_an_open_only_from_the_dashboard(self):
        app = object.__new__(a.App); app.store = self.store; app.config = {'accounts': []}
        with patch.object(a.App, 'card_chat', return_value={'items': []}), patch_everywhere(a, 'now', return_value=NOW), patch_everywhere(a, 'local_tz', return_value=TZ):
            app.action('card_chat', {'suggestion_id': '1' * 16}, owner_dashboard=True)
            app.action('card_chat', {'suggestion_id': '2' * 16, 'cursor': 'c'}, owner_dashboard=True)  # a poll of an open chat
            app.action('card_chat', {'suggestion_id': '3' * 16})  # not the owner's dashboard
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT ref FROM activity_seen WHERE kind='opened'")], ['1' * 16])


if __name__ == '__main__':
    unittest.main()
