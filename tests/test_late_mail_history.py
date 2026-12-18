"""Mail a live read brings in long after it happened is history, never a to-do (machine/sources/gmail.py late).
A mailbox's change listing also lists old messages that were only moved or archived (Outlook lists by lastModifiedDateTime,
and a moved message has a new id): a mailbox archive run brought in tens of thousands of messages from years back as
signals, and the review made to-dos from them for days ("Overdue", from mail more than two years old)."""
import datetime as dt
import tempfile
import unittest
from pathlib import Path
from seams import patch_everywhere  # noqa: E402,F401
import machine.main as machine_main
import machine.sources.gmail as machine_sources_gmail
from machine.store import action_outcomes


def mail(source_id, when):
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'title': 'Re: offsite',
            'occurred_at': when.isoformat(), 'body': 'Do you need an extra night at the hotel?', 'deleted': False,
            'metadata': {'from': 'Colleague <colleague@example.com>', 'thread_id': source_id, 'labels': ['INBOX']}}


class LateMail(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path)
        self.now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)

    def row(self, source_id):
        with self.store.connect() as db:
            return dict(db.execute('SELECT history,analyzed_version,version FROM events WHERE source_id=?', (source_id,)).fetchone())

    def waiting(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute('SELECT source_id FROM events WHERE analyzed_version<version')}

    def test_a_live_read_keeps_old_mail_as_history_and_recent_mail_for_the_review(self):
        page = [mail('years', self.now - dt.timedelta(days=930)), mail('weeks', self.now - dt.timedelta(days=45)),
                mail('today', self.now - dt.timedelta(hours=2)), mail('away', self.now - dt.timedelta(days=12))]
        self.store.commit_page('work', {'cursor': 1}, machine_sources_gmail.late(page, self.store.config))
        self.assertEqual(self.row('years'), {'history': 1, 'analyzed_version': 1, 'version': 1})
        self.assertEqual(self.row('weeks'), {'history': 1, 'analyzed_version': 1, 'version': 1})
        # what came in today, and a mailbox read again after two weeks away, still go to the review
        self.assertEqual(self.waiting(), {'today', 'away'})
        self.assertEqual(self.row('today')['history'], 0)

    def test_a_longer_first_import_window_stays_signals(self):
        page = [mail('weeks', self.now - dt.timedelta(days=45))]
        self.store.commit_page('work', {'cursor': 1}, machine_sources_gmail.late(page, {'bootstrap_days': 60}))
        self.assertEqual(self.row('weeks'), {'history': 0, 'analyzed_version': 0, 'version': 1})

    def test_other_kinds_and_a_search_find_are_left_as_they_were(self):
        chat = {**mail('chat', self.now - dt.timedelta(days=400)), 'kind': 'whatsapp.message'}
        self.store.commit_page('work', {'cursor': 1}, machine_sources_gmail.late([chat], {}))
        self.assertEqual(self.row('chat')['history'], 0)
        self.store.keep_found('work', [mail('found', self.now - dt.timedelta(days=400))])
        self.assertEqual(self.row('found'), {'history': 0, 'analyzed_version': 1, 'version': 1})

    def test_old_mail_kept_as_a_signal_before_is_settled_at_the_next_start(self):
        with self.store.connect() as db:  # as a release before late_mail kept it: a signal, waiting for the review
            for source_id, occurred, seen in (('archived', self.now - dt.timedelta(days=930), self.now - dt.timedelta(days=7)),
                                              ('backlog', self.now - dt.timedelta(days=50), self.now - dt.timedelta(days=50)),
                                              ('recent', self.now - dt.timedelta(days=3), self.now - dt.timedelta(days=3))):
                db.execute('INSERT INTO events(kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at,account_id,'
                           "source_id,history,analyzed_version,first_seen_at) VALUES('gmail.message',?,'t','b','{}',0,?,?,'work',?,0,0,?)",
                           (occurred.isoformat(), source_id, seen.isoformat(), source_id, seen.isoformat()))
        self.store = machine_main.Store(self.path)
        self.assertEqual(self.row('archived'), {'history': 1, 'analyzed_version': 1, 'version': 1})
        # mail that came in on time and only waits behind a long backlog, and recent mail, stay for the review
        self.assertEqual(self.waiting(), {'backlog', 'recent'})

    def test_to_dos_made_from_late_mail_close_once_at_the_next_start_and_on_time_or_touched_ones_stay(self):
        ids = {}
        with self.store.connect() as db:  # mail as a release before late_mail kept it, then reviewed into to-dos
            for source_id, occurred, seen in (('archived', self.now - dt.timedelta(days=930), self.now - dt.timedelta(hours=7)),
                                              ('touched', self.now - dt.timedelta(days=200), self.now - dt.timedelta(hours=7)),
                                              ('on-time', self.now - dt.timedelta(days=50), self.now - dt.timedelta(days=50)),
                                              ('today', self.now - dt.timedelta(hours=8), self.now - dt.timedelta(hours=7))):
                ids[source_id] = db.execute(
                    'INSERT INTO events(kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at,account_id,'
                    "source_id,history,analyzed_version,first_seen_at) VALUES('gmail.message',?,'t','b','{}',0,?,?,'work',?,0,1,?)",
                    (occurred.isoformat(), source_id, seen.isoformat(), source_id, seen.isoformat())).lastrowid
            db.execute("DELETE FROM store_fixes WHERE name='late-mail-todos'")  # a database from before this release
        todo = {name: self.store.suggest(name, 'Reply about ' + name, 'b', event_ids)['id'] for name, event_ids in (
            ('archived', [ids['archived']]), ('touched', [ids['touched']]), ('on-time', [ids['on-time']]),
            ('today', [ids['today']]), ('mixed', [ids['archived'], ids['today']]))}
        self.store.decide(todo['touched'], 'other', 'Ask them first', 'd-touched', 'dashboard')  # the owner's word on it
        self.store = machine_main.Store(self.path)

        def states():
            with self.store.connect() as db:
                return {name: tuple(db.execute('SELECT status,expired_at IS NOT NULL FROM suggestions WHERE id=?', (sid,)).fetchone())
                        for name, sid in todo.items()}
        settled = states()
        self.assertEqual(settled['archived'], ('completed', 1))  # closed as Not needed, by itself
        # mail that was new when it came in, a to-do that also rests on such mail, and one the owner touched stay as they were
        self.assertEqual({name: s[0] for name, s in settled.items() if name != 'archived'},
                         {'touched': 'instructions', 'on-time': 'pending', 'today': 'pending', 'mixed': 'pending'})
        with self.store.connect() as db:
            self.assertEqual([(o['kind'], o['judged_by']) for o in action_outcomes.of(db, 'todo', todo['archived'])], [('not_needed', 'rule:late_mail')])
            self.assertEqual(db.execute("SELECT count(*) FROM deliveries WHERE suggestion_id=? AND status='queued'", (todo['archived'],)).fetchone()[0], 0)
        # once: after the owner brings it back, the next start leaves it
        self.store.decide(todo['archived'], 'undo', '', 'u1', 'dashboard')
        self.store = machine_main.Store(self.path)
        self.assertEqual(states()['archived'], ('pending', 0))


if __name__ == '__main__':
    unittest.main()
