"""The two daily counts of finished to-dos a review may have missed (machine/runs/after_writing.py): marked done by the owner within a day
of writing in the to-do's own conversation, and still open 3 quiet days after it. Numbers only, by index and with limits."""
import importlib.util, json, sqlite3, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo

spec = importlib.util.spec_from_file_location('after_writing_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from machine.runs import activity, after_writing
from machine.store import decision_rows as rows
from machine.store.core import OWN_SLACK_IDS, enrichment

TZ = ZoneInfo('UTC')
NOW = '2026-10-29T15:00:00+00:00'
OWNER, ITSELF = (rows.OWNER, 'dashboard'), (rows.MODEL, rows.AUTOMATIC)


def on(day, hour=12):
    return f'2026-10-{day:02}T{hour:02}:00:00+00:00'


class AfterWriting(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'events.sqlite'
        self.store, self.n = a.Store(self.path, protect=True), 0  # sealed, as a Machine keeps it
        with self.store.connect() as db:
            enrichment.set_pref(db, OWN_SLACK_IDS, json.dumps(['U1']))

    def message(self, at, metadata, kind='gmail.message'):
        self.n += 1
        self.store.commit_page('box', {}, [{'account_id': 'box', 'source_id': f'm{self.n}', 'kind': kind, 'occurred_at': at, 'title': 'Fence paint',
                                            'body': 'secret words', 'deleted': False, 'metadata': metadata}])
        with self.store.connect() as db:
            return db.execute("SELECT id FROM events WHERE source_id=?", (f'm{self.n}',)).fetchone()[0]

    def mail(self, thread, at, own=False):
        return self.message(at, {'thread_id': thread, 'from': 'You <owner@example.com>' if own else 'Sam <sam@example.com>', 'labels': ['SENT'] if own else ['INBOX']})

    def todo(self, event_id, at, status='pending', **columns):
        self.n += 1
        sid = f'{self.n:016x}'
        with self.store.connect() as db:
            db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,?,?)',
                       (sid, sid, 'Choose the color for Sam', 'Private body', json.dumps([event_id]), '["box"]', status, at))
            if columns:
                db.execute('UPDATE suggestions SET handled_hint=?,outcome=? WHERE id=?', (columns.get('hint'), columns.get('outcome'), sid))
        return sid

    def decide(self, sid, choice, at, who=OWNER):
        with self.store.connect() as db:
            rows.write(db, a.uuid.uuid4().hex, sid, choice, '', 'dashboard' if who is OWNER else 'assistant', at, who=who)

    def counts(self, current=NOW):
        db = sqlite3.connect(self.path)  # as the health report's agent reads it: without the message key
        self.addCleanup(db.close)
        self.report = activity.report(db, TZ, current)
        return {kind: {d['day'][-2:]: d[kind] for d in self.report['days'] if d[kind]} for kind in ('done_after_writing', 'open_after_writing')}

    def test_marked_done_within_a_day_of_writing(self):
        def ticked(name, wrote, at, **more):
            sid = self.todo(self.mail(name, on(24)), on(24, 13), 'completed', **more)
            self.mail(name, wrote, own=True)
            self.decide(sid, 'complete', at, more.get('who', OWNER))
            return sid
        ticked('t1', on(27), on(27, 15))
        ticked('t2', on(27), on(28, 11))                                  # the next day, within 24 hours
        ticked('t3', on(26), on(27, 15))                                  # over a day later
        ticked('t4', on(24, 12), on(24, 15))                              # written before the to-do was made
        ticked('t5', on(27), on(27, 15), who=ITSELF)                      # it closed by itself
        ticked('t6', on(27), on(27, 15), hint='{"reason":"seen"}')        # it looked done already
        sid = ticked('t7', on(27), on(27, 15))                            # The Machine sent that one after Send
        with self.store.connect() as db:
            db.execute('INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) VALUES(?,?,?,?,?,?,?,?,?,?)',
                       ('j', sid, 'r', '{"kind":"email"}', 'sent', on(27), on(27), 'x', 'dashboard', ''))
        other = self.todo(self.mail('t8', on(24)), on(24, 13), 'completed')  # only the other side wrote
        self.mail('t8', on(27)); self.decide(other, 'complete', on(27, 15))
        self.assertEqual(self.counts()['done_after_writing'], {'27': 1, '28': 1})

    def test_still_open_three_quiet_days_after_writing(self):
        def left(name, *after, status='pending', wrote=on(24), **more):
            sid = self.todo(self.mail(name, on(22)), on(22, 13), status, **more)
            self.mail(name, wrote, own=True)
            for at in after:
                self.mail(name, at)
            return sid
        left('t1')
        left('t2', on(28))                                                  # an answer only after the 3 days
        left('t3', on(25))                                                  # they answered: it goes on
        left('t4', wrote=on(27))                                            # not 3 days yet
        left('t5', status='snoozed')
        left('t6', outcome='{"state":"waiting","waiting_on":"Sam to paint"}')
        left('t7', hint='{"reason":"seen"}')
        self.decide(left('t8'), 'other', on(25))                            # the owner did something with it
        self.decide(left('t9', status='completed'), 'complete', on(23))     # closed before they wrote
        self.decide(left('t10', status='completed'), 'complete', on(28))    # closed after the 3 days: it was open that long
        self.assertEqual(self.counts()['open_after_writing'], {'27': 3})
        self.assertEqual(self.counts(on(30))['open_after_writing'], {'27': 3, '30': 1})  # the same days say the same later on

    def test_a_chat_with_one_person_counts_a_group_or_channel_does_not(self):
        def chat(kind, metadata, own):
            sid = self.todo(self.message(on(24), metadata, kind), on(24, 13), 'completed')
            self.message(on(27), {**metadata, **own}, kind); self.decide(sid, 'complete', on(27, 15))
        chat('whatsapp.message', {'chat_id': '1@s.whatsapp.net', 'from_me': False}, {'from_me': True})
        chat('whatsapp.message', {'chat_id': '1@g.us', 'from_me': False}, {'from_me': True})
        chat('linkedin.message', {'conversation_id': 'c1', 'from_me': False}, {'from_me': True})
        chat('slack.message', {'channel_id': 'D1', 'user_id': 'U2'}, {'user_id': 'U1'})
        chat('slack.message', {'channel_id': 'C1', 'user_id': 'U2'}, {'user_id': 'U1'})
        self.assertEqual(self.counts()['done_after_writing'], {'27': 3})

    def test_with_the_message_key_it_says_the_same_and_numbers_only(self):
        self.mail('t1', on(24), own=True)
        sid = self.todo(self.mail('t1', on(23)), on(23, 13)); self.assertTrue(sid)
        expected = self.counts()
        self.assertEqual(expected['open_after_writing'], {'27': 1})
        with self.store.connect() as db:
            self.assertEqual(activity.report(db, TZ, NOW)['days'], self.report['days'])
        text = json.dumps(self.report)
        for secret in ('Sam', 'example.com', 'secret', 'Private', 'Fence', sid):
            self.assertNotIn(secret, text)

    def test_without_its_index_a_conversation_is_not_counted(self):
        self.todo(self.mail('t1', on(23)), on(23, 13)); self.mail('t1', on(24), own=True)
        with self.store.connect() as db:
            db.execute('DROP INDEX events_thread_id')
        self.assertEqual(self.counts()['open_after_writing'], {})

    def test_a_very_long_thread_is_not_read(self):
        self.todo(self.mail('t1', on(23)), on(23, 13)); self.mail('t1', on(24), own=True)
        with patch.dict(after_writing._LENGTH, thread_id=after_writing._LENGTH['thread_id'].replace('LIMIT 201', 'LIMIT 2')), patch.object(after_writing, 'SHORT', 1):
            self.assertEqual(self.counts()['open_after_writing'], {})
        self.assertEqual(self.counts()['open_after_writing'], {'27': 1})

    def test_every_search_uses_its_conversations_index(self):
        with self.store.connect() as db:
            for key, sql in after_writing._WROTE.items():
                plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, ('v', 'box', 'k', '', '~', 1)))
                self.assertIn(f'SEARCH events USING INDEX {after_writing.INDEXES[key]} (<expr>=?', plan)
                self.assertEqual('occurred_at>?' in plan, key in after_writing.TIMED, plan)
            plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + after_writing._EVIDENCE, ('x', 1)))
            self.assertNotIn('SCAN', plan)


if __name__ == '__main__':
    unittest.main()
