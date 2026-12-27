"""Time drains (machine/routines/drains.py): what the owner does again and again, counted once a day in plain code, nothing said
to anyone, no word of it kept, and gone with the message or to-do it came from. All made up."""
import contextlib
import datetime as dt
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

import cli
import machine.main as machine_main
from machine import steps_apart
from machine.app import workers
from machine.routines import drains
from machine.store import core as store_core

TZ = ZoneInfo('Europe/Brussels')
NOW = dt.datetime(2026, 12, 21, 9, tzinfo=TZ)
ME = 'sam@harbor.example'
CONFIG = {'time_drains': True, 'accounts': [{'id': 'w', 'email': ME}, {'id': 'home', 'email': 'sam@home.example'}, {'id': 'wa'}, {'id': 'sl'}]}


class Base(unittest.TestCase):
    protect = False

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'e.sqlite'
        self.store = machine_main.Store(self.path, protect=self.protect)
        self.n = 0

    def event(self, days_ago, kind='gmail.message', title='', account='w', hour=10, **meta):
        self.n += 1
        at = (NOW.replace(hour=hour) - dt.timedelta(days=days_ago)).astimezone(dt.timezone.utc).isoformat()
        with self.store.connect() as db:
            return db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,?,?)',
                              (account, f's{self.n}', kind, at, title, 'secret words', json.dumps(meta), 'h', at)).lastrowid

    def sent(self, days_ago, title, to='Ann Doe <ann@acme.example>', thread=None, account='w', **meta):
        return self.event(days_ago, title=title, account=account, **{'from': f'Sam <{ME}>', 'to': to, 'labels': ['SENT'], 'thread_id': thread or f't{self.n}', **meta})

    def got(self, days_ago, title, thread, **meta):
        return self.event(days_ago, title=title, **{'from': 'Ann Doe <ann@acme.example>', 'to': ME, 'labels': ['INBOX'], 'thread_id': thread, **meta})

    def done(self, days_ago, title, actor='owner', account='w'):
        self.n += 1
        sid, at = f'todo{self.n}', (NOW - dt.timedelta(days=days_ago)).isoformat()
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,'','[]',?,'completed',?)", (sid, 'k' + sid, title, json.dumps([account]), at))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at,actor) VALUES(?,?,'complete','','dashboard',?,?)", ('d' + sid, sid, at, actor))
            db.execute("INSERT INTO todo_moves(suggestion_id,at,from_status,to_status,reason) VALUES(?,?,'pending','completed','complete')", (sid, at))
        return sid

    def step(self, now=NOW, config=CONFIG, **k):
        return drains.step(self.store, config, now, ('U1',), **k)

    def rows(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM time_drain_times ORDER BY at,ref')]

    def kinds(self):
        return {r['event_id'] or r['suggestion_id']: r['kind'] for r in self.rows()}

    def report(self, now=NOW):
        with self.store.connect() as db:
            return drains.report(db, now, TZ)


class Counted(Base):
    def test_writing_again_without_an_answer(self):
        first, second, third = self.sent(20, 'Timesheets', thread='a'), self.sent(15, 'Re: Timesheets', thread='a'), self.sent(9, 'Re: Timesheets', thread='a')
        self.sent(20, 'Offer', thread='b'); self.got(18, 'Re: Offer', 'b'); after = self.sent(15, 'Re: Offer', thread='b')  # answered in between
        self.sent(20, 'Lunch', thread='c'); soon = self.sent(19, 'Re: Lunch', thread='c')  # a day later: an afterthought
        self.sent(60, 'Tax', thread='d'); late = self.sent(20, 'Re: Tax', thread='d')      # weeks later: another matter
        self.step()
        kinds = self.kinds()
        self.assertEqual((kinds[first], kinds[second], kinds[third]), ('sent', 'chase', 'chase'))
        self.assertFalse({after, soon, late} & set(kinds))
        chases = {r['key'] for r in self.rows() if r['kind'] == 'chase'}
        self.assertEqual(len(chases), 1)

    def test_writing_again_in_a_chat_with_one_person_only(self):
        def twice(kind, account, **meta):
            self.event(12, kind, 'Ann', account, **meta)
            return self.event(8, kind, 'Ann', account, **meta)
        yes = [twice('whatsapp.message', 'wa', chat_id='32470@s.whatsapp.net', from_me=True, chat_name='Ann'),
               twice('slack.message', 'sl', channel_id='D01', user_id='U1'), twice('linkedin.message', 'li', conversation_id='c1', from_me=True),
               twice('teams.message', 'te', chat_id='x', chat_kind='oneOnOne', from_me=True)]
        no = [twice('whatsapp.message', 'wa', chat_id='1@g.us', from_me=True), twice('slack.message', 'sl', channel_id='C01', user_id='U1'),
              twice('telegram.message', 'tg', chat_id='5', chat_kind='group', from_me=True), twice('linkedin.message', 'li', conversation_id='c2', group=True, from_me=True),
              twice('whatsapp.message', 'wa', chat_id='2@s.whatsapp.net', from_me=False)]
        self.step()
        self.assertEqual({k: v for k, v in self.kinds().items()}, dict.fromkeys(yes, 'chase'))
        self.assertFalse(set(no) & set(self.kinds()))

    def test_the_same_mail_answer_and_forward(self):
        reports = [self.sent(d, f'Weekly report {d}', 'team@harbor.example, boss@harbor.example') for d in (30, 19, 2)]
        answers = []
        for d in (28, 17, 3):
            self.got(d, 'Approve the hours', f'h{d}', )
            answers.append(self.event(d, title='Re: Approve the hours', hour=12, **{'from': ME, 'to': 'ann@acme.example', 'labels': ['SENT'], 'thread_id': f'h{d}'}))
        forwards = [self.sent(d, f'Fwd: School {d}', 'Kim <kim@home.example>') for d in (25, 12, 4)]
        self.sent(3, 'Fwd: School', 'kim@home.example, lee@home.example')  # to two people: no hand-over
        self.sent(3, 'Note to self', ME)
        self.event(3, title='Re: Approve the hours', **{'from': ME, 'to': 'ann@acme.example', 'labels': ['SENT'], 'thread_id': 'z', 'auto_submitted': 'auto-replied', 'in-reply-to': '<x>'})
        self.step()
        self.assertEqual(self.kinds(), {**dict.fromkeys(reports, 'sent'), **dict.fromkeys(answers, 'reply'), **dict.fromkeys(forwards, 'forward')})
        self.assertEqual(len({r['key'] for r in self.rows()}), 3)

    def test_any_script_and_each_account_apart(self):
        for title in ('Отчёт за неделю 51', 'Отчёт за неделю 50', '週報 12', '週報 13', '請求書'):
            self.sent(5, title, 'ann@acme.example')
        self.sent(5, 'Weekly report', 'ann@acme.example')
        self.sent(5, 'Weekly report', 'ann@acme.example', account='home')
        self.step()
        self.assertEqual(sorted(d['times'] for d in self.report()['drains']), [1, 1, 1, 2, 2])

    def test_to_dos_the_owner_closed_and_skills_followed(self):
        mine = [self.done(d, f'Pay the cleaner {d}') for d in (20, 9)]
        self.done(5, 'Pay the cleaner', actor='machine')
        series = self.done(4, 'Pay the cleaner')
        with self.store.connect() as db:
            db.execute("INSERT INTO recurring_cards(suggestion_id,series_id,due,created_at) VALUES(?,'s','2026-12-17','x')", (series,))
            for sid in mine:
                for how in ('opened', 'failed'):
                    db.execute("INSERT INTO memory_use(at,purpose,run_id,suggestion_id,kind,row_id,how) VALUES(?,'run','r',?,'skill','file-expenses',?)", (NOW.isoformat(), sid, how))
        self.step()
        self.assertEqual(sorted((r['kind'], r['suggestion_id']) for r in self.rows()), sorted((k, s) for s in mine for k in ('todo', 'skill')))
        self.assertEqual(len({r['key'] for r in self.rows()}), 2)


class Kept(Base):
    protect = True

    def test_no_name_address_or_word_is_kept(self):
        self.sent(20, 'Timesheets for Zebra', thread='a'); self.sent(15, 'Re: Timesheets for Zebra', thread='a'); self.done(3, 'Call Zebra')
        self.step()
        self.assertEqual(len(self.rows()), 3)
        said = json.dumps(self.rows()).lower()
        for word in ('zebra', 'ann', 'acme', 'timesheets', 'secret', 'call'):
            self.assertNotIn(word, said)
        self.assertEqual({d['name'] for d in self.report()['drains']}, {'Ann', 'Timesheets for Zebra', 'Call Zebra'})  # read when asked

    def test_what_goes_takes_its_rows(self):
        a, b, c = (self.sent(d, 'Weekly report') for d in (20, 12, 5))
        todo, other = self.done(3, 'Call'), self.done(2, 'Post')
        self.step()
        self.assertEqual(len(self.rows()), 5)
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (a,))
            source = db.execute('SELECT source_id FROM events WHERE id=?', (b,)).fetchone()[0]
            store_core.exclude_sources(db, 'w', [source])
            db.execute('DELETE FROM decisions WHERE suggestion_id=?', (todo,))
            db.execute('DELETE FROM suggestions WHERE id=?', (todo,))
        self.assertEqual({r['event_id'] or r['suggestion_id'] for r in self.rows()}, {c, other})

    def test_a_message_that_goes_while_it_is_counted_is_not_kept(self):
        event = self.sent(5, 'Weekly report')

        def look(store, *given):
            found = drains.look_here(store, *given)
            with store.connect() as db:
                db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
            return found
        self.step(look_apart=look)
        self.assertEqual(self.rows(), [])

    def test_a_child_finds_the_same_and_writes_nothing(self):
        self.sent(20, 'Timesheets', thread='a'); self.sent(15, 'Re: Timesheets', thread='a')
        given = ({'event_id': 0, 'move_id': 0, 'use_id': 0}, '2026-01-01', [ME], ['U1'])
        self.assertEqual(steps_apart.time_drains(self.store, *given), drains.look_here(self.store, *given))
        self.assertEqual(self.rows(), [])


class Nightly(Base):
    def test_off_by_default_and_nothing_read(self):
        self.sent(5, 'Weekly report')
        look = mock.Mock()
        self.assertIsNone(self.step(config={'accounts': []}, look_apart=look))
        look.assert_not_called()
        self.assertIn(drains.FLAG, workers.LIVE_ENGINE)

    def test_once_a_day_only_what_is_new_and_never_in_the_quiet_hours(self):
        self.sent(5, 'Weekly report')
        self.assertIsNone(self.step(NOW.replace(hour=2)))
        self.assertEqual(self.step(), 1)
        look = mock.Mock(side_effect=drains.look_here)
        self.assertIsNone(self.step(NOW.replace(hour=20), look_apart=look))
        look.assert_not_called()
        event = self.sent(1, 'Weekly report')
        self.assertEqual(self.step(NOW + dt.timedelta(days=1), look_apart=look), 1)
        self.assertEqual(look.call_args[0][1]['event_id'], event - 1)

    def test_the_first_count_goes_in_pieces(self):
        for d in range(1, 8):
            self.sent(d, 'Weekly report')

        def short(store, *given):
            with store.connect() as db:
                return drains.look(db, *given, seconds=0)
        with mock.patch.object(drains, 'BATCH', 3):
            self.assertEqual(self.step(look_apart=short), 3)
            self.assertFalse(self.report()['ready'])
            self.assertEqual([self.step(look_apart=short), self.step(look_apart=short)], [3, 1])
        self.assertTrue(self.report()['ready'])
        self.assertIsNone(self.step())
        self.assertEqual(len(self.rows()), 7)

    def test_a_busy_computer_tries_again(self):
        self.sent(5, 'Weekly report')
        self.assertIsNone(self.step(look_apart=lambda *a: None))
        self.assertEqual(self.step(), 1)

    def test_history_that_comes_in_later_corrects_what_came_after_it(self):
        later = self.sent(10, 'Re: Timesheets', thread='a', **{'in-reply-to': '<x>'})
        self.step()
        self.assertEqual(self.kinds(), {later: 'reply'})
        first = self.sent(15, 'Timesheets', thread='a')
        self.step(NOW + dt.timedelta(days=1))
        self.assertEqual(self.kinds(), {first: 'sent', later: 'chase'})

    def test_half_a_year_is_kept(self):
        self.sent(200, 'Weekly report'); kept = self.sent(170, 'Weekly report')
        self.step()
        self.assertEqual(list(self.kinds()), [kept])
        self.step(NOW + dt.timedelta(days=30))
        self.assertEqual(self.rows(), [])


class Shown(Base):
    def test_the_most_frequent_first_and_what_is_often_enough(self):
        for d in (24, 17, 10, 3):  # three times again, in three weeks
            self.sent(d, 'Timesheets', thread='a')
        for d in (30, 23, 16, 9, 2):
            self.sent(d, 'Weekly report', 'team@harbor.example')
        for d in (4, 3, 2):
            self.done(d, 'Pay the cleaner')
        self.step()
        found = self.report()
        self.assertEqual([(d['kind'], d['name'], d['times'], d['enough']) for d in found['drains'][:3]],
                         [('sent', 'Weekly report', 5, True), ('chase', 'Ann', 3, True), ('todo', 'Pay the cleaner', 3, False)])
        self.assertEqual(found['counts']['chase'], {3: 1})

    def test_the_command_only_reads(self):
        for d in (24, 17, 10, 3):
            self.sent(d, 'Timesheets', thread='a')
        self.step()

        def run(*argv):
            out = io.StringIO()
            with mock.patch.object(cli, 'load_config', return_value={**CONFIG, 'database': str(self.path)}), \
                    mock.patch.object(cli, 'call', side_effect=AssertionError('asks the service nothing')), mock.patch.object(cli.timeutil, 'clock', return_value=NOW), \
                    contextlib.redirect_stdout(out):
                cli.main(['drains', *argv])
            return out.getvalue()
        before = self.rows()
        self.assertIn('*   3 times in 3 weeks', run())
        self.assertIn('Wrote again to Ann', run())
        self.assertEqual(json.loads(run('--json', '--limit', '1'))['drains'][0]['times'], 3)
        self.assertEqual(self.rows(), before)


if __name__ == '__main__':
    unittest.main()
