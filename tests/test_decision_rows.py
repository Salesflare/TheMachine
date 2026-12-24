"""Decisions bound and typed (machine/store/decision_rows.py): a decision said what was chosen and when, but not which
version of the to-do it answered, who made it, where, or until when a snooze ran. Now each row says so, what nobody
noted stays unknown, and nothing about what may be decided changes."""
import inspect
import sqlite3
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine import talk_live
from machine.store import decision_rows, proposals
from pinned import pinned

NOW = '2026-11-10T10:00:00+00:00'
PHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 26_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 TheMachineApp/1'
DESKTOP = 'TheMachineDesktop/1.4.0 (linux)'
BROWSER = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/141.0 Safari/537.36'
OLD = 'CREATE TABLE decisions(id TEXT PRIMARY KEY, suggestion_id TEXT, choice TEXT, feedback TEXT, source TEXT, created_at TEXT, UNIQUE(source,id))'


def mail(source_id):
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': NOW, 'title': 'Pricing',
            'body': 'Could you send the pricing?', 'deleted': False, 'metadata': {'from': 'Sam <sam@example.com>', 'thread_id': 't-' + source_id, 'labels': ['INBOX']}}


def draft(body, revision):
    return {'kind': 'email', 'label': 'Reply to Sam', 'to': ['sam@example.com'], 'to_name': 'Sam', 'from': 'me@example.com',
            'subject': 'Re: Pricing', 'body': body, 'account_id': 'work', 'revision': revision}


class Case(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        clock = pinned(NOW)
        self.pin = clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [mail('one'), mail('two')])

    def todo(self, key='task', events=(1,)):
        sid = self.store.suggest(key, 'Send Sam the pricing', 'Sam asked for the pricing. I can draft it.', list(events))['id']
        self.store.decide(sid, 'accept', '', 'click-' + key, 'dashboard')
        return sid

    def row(self, decision_id):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM decisions WHERE id=?', (decision_id,)).fetchone())

    def on_screen(self, sid):
        """The `rev` the status gives the page for this to-do."""
        return next(s for s in self.store.snapshot([], connectors=False)['suggestions'] if s['id'] == sid).get('rev')

    def tap(self, sid, choice, decision_id, rev, agent=BROWSER, **more):
        """An owner's tap as the web handler carries it out: the page's `rev` and its User-Agent around the action."""
        with decision_rows.tapped({'suggestion_id': sid, 'rev': rev}, agent):
            return self.store.decide(sid, choice, 'A note' if choice == 'other' else '', decision_id, 'dashboard', **more)


class Bound(Case):
    def test_an_update_that_lands_while_a_to_do_is_open_leaves_the_decision_on_the_version_shown(self):
        sid = self.todo()
        self.store.prepare(sid, 'Draft 1 is ready.', next_action=draft('Hi Sam, version 1.', 'r1'))
        seen = self.on_screen(sid)  # the page has this one open
        self.pin.move(minutes=5)
        self.store.prepare(sid, 'Draft 2 is ready.', next_action=draft('Hi Sam, version 2.', 'r2'))  # in the background
        newest = self.on_screen(sid)
        self.assertEqual((seen, newest), (2, 3))
        self.tap(sid, 'reject', 'tap-1', seen)
        row = self.row('tap-1')
        self.assertEqual((row['on_revision'], row['actor'], row['surface']), (seen, 'owner', 'dashboard'))
        with self.store.connect() as db:
            shown = db.execute('SELECT body FROM proposal_revisions WHERE suggestion_id=? AND revision=?', (sid, row['on_revision'])).fetchone()
        self.assertEqual(shown['body'], 'Draft 1 is ready.')  # the columns name one row of the log: what they had in front of them

    def test_the_status_gives_each_to_do_its_newest_revision_and_no_decision_column_more(self):
        sid = self.todo()
        status = self.store.snapshot([], connectors=False)
        self.assertEqual(next(s for s in status['suggestions'] if s['id'] == sid)['rev'], 1)
        self.assertFalse(set(status['decisions'][0]) & set(decision_rows.COLUMNS))

    def test_what_nobody_noted_stays_unknown(self):
        sid, other = self.todo(), self.todo('other', (2,))
        self.assertIsNone(self.row('click-task')['on_revision'])  # a client that sends no number
        self.store.decide(sid, 'other', 'Make it shorter', 'note-1', 'dashboard')
        for decision_id, rev in (('none', None), ('far', 99), ('text', '1'), ('yes', True), ('zero', 0)):
            with self.subTest(rev=rev):
                with decision_rows.tapped({'suggestion_id': sid, 'rev': rev}, BROWSER):
                    self.store.decide(sid, 'other', 'A note', decision_id, 'dashboard')
                self.assertIsNone(self.row(decision_id)['on_revision'])
        with decision_rows.tapped({'suggestion_id': other, 'rev': 1}, BROWSER):  # the tap was on another to-do
            self.store.decide(sid, 'other', 'A note', 'elsewhere', 'dashboard')
        self.assertIsNone(self.row('elsewhere')['on_revision'])
        with decision_rows.tapped({'suggestion_id': sid, 'rev': 1}, BROWSER):
            self.store.decide(sid, 'other', 'A note', 'known', 'dashboard')
        self.assertEqual(self.row('known')['on_revision'], 1)

    def test_a_later_version_nobody_dated_leaves_the_revision_empty(self):
        sid = self.todo()
        with self.store.connect() as db:  # a writer with no hook: the log catches it at the decision, without a time
            db.execute("UPDATE suggestions SET body='Other words, written by code that logged nothing.' WHERE id=?", (sid,))
        self.tap(sid, 'complete', 'tap-1', 1)
        self.assertIsNone(self.row('tap-1')['on_revision'])  # the screen may have had either: never the newest by default
        with self.store.connect() as db:
            self.assertEqual([r['made_at'] is None for r in db.execute('SELECT made_at FROM proposal_revisions WHERE suggestion_id=? ORDER BY revision', (sid,))],
                             [False, True])

    def test_only_the_owners_own_row_takes_what_the_tap_carried(self):
        sid = self.todo()
        with self.store.connect() as db, decision_rows.tapped({'suggestion_id': sid, 'rev': 1}, PHONE):
            decision_rows.write(db, 'rule-1', sid, 'update', '', 'assistant', who=decision_rows.BY_RULE)
            decision_rows.write(db, 'mate-1', sid, 'other', 'Their answer', 'fleet', who=decision_rows.AS_NAMED)
            decision_rows.write(db, 'mine-1', sid, 'other', 'Mine', 'dashboard', who=decision_rows.AS_NAMED)
        self.assertEqual([(self.row(d)['on_revision'], self.row(d)['actor'], self.row(d)['surface']) for d in ('rule-1', 'mate-1', 'mine-1')],
                         [(None, 'machine-rule', 'automatic'), (None, 'teammate', 'fleet'), (1, 'owner', 'phone_app')])

    def test_nothing_is_refused_or_asked_for_a_number(self):
        sid = self.todo()
        for n, rev in enumerate((None, 99, 'x', -3)):
            self.assertEqual(self.tap(sid, 'other', f'note-{n}', rev)['status'], self.store.decide(sid, 'other', 'A note', f'plain-{n}', 'dashboard')['status'])


class Typed(Case):
    def test_a_snooze_keeps_its_time(self):
        sid = self.todo()
        self.tap(sid, 'snooze', 'later-1', 1, snoozed_until='2026-11-12T09:00:00+00:00')
        with self.store.connect() as db:
            first = db.execute('SELECT snoozed_until FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
        self.assertEqual(self.row('later-1')['until'], first)
        self.assertTrue(first.startswith('2026-11-12T09:00'))
        self.tap(sid, 'snooze', 'later-2', 1, snoozed_until='2026-11-20T09:00:00+00:00')  # moved: the to-do's row holds only this one
        self.assertEqual(self.row('later-1')['until'], first)
        self.assertTrue(self.row('later-2')['until'].startswith('2026-11-20T09:00'))
        self.assertIsNone(self.row('click-task')['until'])

    def test_where_a_tap_came_in(self):
        sid = self.todo()
        for decision_id, agent, surface in (('a', BROWSER, 'dashboard'), ('b', PHONE, 'phone_app'), ('c', DESKTOP, 'desktop_app'), ('d', None, 'dashboard'),
                                            ('notify-1', PHONE, 'notification'), ('chat-voice-1', BROWSER, 'talk'), ('talk-1', BROWSER, 'talk'),
                                            ('chat-1', BROWSER, 'chat'), ('chat-talk-1', BROWSER, 'talk')):
            with self.subTest(decision_id=decision_id):
                self.tap(sid, 'other', decision_id, 1, agent)
                self.assertEqual((self.row(decision_id)['actor'], self.row(decision_id)['surface']), ('owner', surface))

    def test_who_and_where_by_source_and_id(self):
        for source, decision_id, expected in (
                ('dashboard', 'x', ('owner', 'dashboard')), ('telegram', 'telegram:1', ('owner', 'telegram')), ('voice', 'voice:1', ('owner', 'talk')),
                ('fleet', 'fleet-1', ('teammate', 'fleet')), ('fleet', 'fleet-handoff-wait-1', ('machine-rule', 'fleet')),
                ('handled', 'handled:1', ('machine-model', 'automatic')), ('assistant', 'asked:1', ('machine-model', 'chat')),
                ('assistant', 'sent:1', ('machine-rule', 'automatic')), ('assistant', 'update:1', ('machine', 'automatic')),
                ('signed_in', 'x', ('machine-rule', 'automatic')), ('ai:claude', 'x', ('ai:claude', 'connected_ai')), ('ai:', 'x', ('unknown', 'unknown')),
                ('', '', ('unknown', 'unknown')), ('something-new', 'x', ('unknown', 'unknown')),
                # an id is the client's to choose: under another source it makes nobody the owner
                ('assistant', 'notify-1', ('machine', 'automatic')), ('fleet', 'telegram:1', ('teammate', 'fleet'))):
            with self.subTest(source=source, decision_id=decision_id):
                self.assertEqual(decision_rows.named(source, decision_id), expected)
                self.assertIn(expected[1], decision_rows.SURFACES)

    def test_a_writer_cannot_leave_out_who(self):
        self.assertIs(inspect.signature(decision_rows.write).parameters['who'].default, inspect.Parameter.empty)
        with self.store.connect() as db, self.assertRaises(TypeError):
            decision_rows.write(db, 'd', 's', 'other', '', 'dashboard')

    def test_every_row_the_store_writes_is_typed(self):
        sid = self.todo()
        self.store.prepare(sid, 'Draft 1 is ready.', next_action=draft('Hi Sam.', 'r1'))
        self.store.decide(sid, 'snooze', '', 'later-1', 'telegram')
        self.store.decide(sid, 'complete', '', 'done-1', 'dashboard')
        with self.store.connect() as db:
            rows = db.execute('SELECT id,actor,surface FROM decisions').fetchall()
        self.assertGreaterEqual(len(rows), 3)
        self.assertEqual([r['id'] for r in rows if not r['actor'] or r['surface'] not in decision_rows.SURFACES], [])


class Before(unittest.TestCase):
    """Rows from before these columns."""

    def old(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        db = sqlite3.connect(Path(temp.name) / 'old.sqlite')
        self.addCleanup(db.close)
        db.row_factory = sqlite3.Row
        db.execute(OLD)
        db.executemany('INSERT INTO decisions VALUES(?,?,?,?,?,?)', [
            ('click-1', 's1', 'accept', '', 'dashboard', NOW), ('telegram:9', 's1', 'snooze', '', 'telegram', NOW), ('handled:s1', 's1', 'complete', 'It was answered', 'handled', NOW),
            ('asked:j1', 's1', 'accept', '', 'assistant', NOW), ('sent:j1', 's1', 'snooze', 'Sent', 'assistant', NOW), ('update:1', 's1', 'update', '', 'assistant', NOW),
            ('fleet-7', 's2', 'other', 'Their answer', 'fleet', NOW), ('odd', 's2', 'other', '', 'a-source-from-long-ago', NOW)])
        return db

    def test_old_rows_get_who_once_and_nothing_else(self):
        db = self.old()
        decision_rows.ensure(db)
        rows = {r['id']: dict(r) for r in db.execute('SELECT * FROM decisions')}
        self.assertEqual({k: v['actor'] for k, v in rows.items()},
                         {'click-1': 'owner', 'telegram:9': 'owner', 'handled:s1': 'machine-model', 'asked:j1': 'machine-model', 'sent:j1': 'machine-rule',
                          'update:1': 'machine', 'fleet-7': 'teammate', 'odd': 'unknown'})
        self.assertEqual({(v['on_revision'], v['surface'], v['until']) for v in rows.values()}, {(None, None, None)})  # never noted, never guessed
        self.assertEqual(rows['handled:s1']['feedback'], 'It was answered')
        db.execute("UPDATE decisions SET actor='kept' WHERE id='odd'")
        db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('raw','s1','accept','','dashboard',?)", (NOW,))
        decision_rows.ensure(db)  # a second start: no second pass
        self.assertEqual([r[0] for r in db.execute("SELECT actor FROM decisions WHERE id IN ('odd','raw') ORDER BY id")], ['kept', None])

    def test_a_store_opened_on_an_older_database_keeps_its_rows_and_writes_new_ones(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'events.sqlite'
        with pinned(NOW):
            store = machine_main.Store(path)
            store.commit_page('work', {}, [mail('one')])
            sid = store.suggest('task', 'Send Sam the pricing', 'Sam asked for the pricing.', [1])['id']
            store.decide(sid, 'accept', '', 'click-1', 'dashboard')
            with store.connect() as db:  # as an older release left it
                for name in decision_rows.COLUMNS:
                    db.execute(f'ALTER TABLE decisions DROP COLUMN {name}')
            again = machine_main.Store(path)
            again.decide(sid, 'complete', '', 'done-1', 'dashboard')
            with again.connect() as db:
                rows = [tuple(r) for r in db.execute('SELECT id,actor,surface FROM decisions ORDER BY rowid')]
        self.assertEqual(rows, [('click-1', 'owner', None), ('done-1', 'owner', 'dashboard')])


class Talk(Case):
    def test_a_spoken_yes_names_the_revision_talk_read_out(self):
        sid = self.todo()
        self.store.prepare(sid, 'Draft 1 is ready.', next_action=draft('Hi Sam, version 1.', 'r1'))
        with self.store.connect() as db:
            self.assertIsNone(proposals.read_out(db, sid, 'r1'))  # nothing read out yet: unknown
            talk_live.saw(db, sid, 'r1', 'digest', 5, proposals.presented(db, sid, 'r1'), 'draft_read_aloud')
            said = proposals.read_out(db, sid, 'r1')
            self.assertEqual((said, proposals.read_out(db, sid, 'r2')), (2, None))
            with decision_rows.tapped({'suggestion_id': sid, 'rev': said}, surface='talk'):
                decision_rows.write(db, 'voice:1', sid, 'send', '', 'voice', who=decision_rows.AS_NAMED)
        row = self.row('voice:1')
        self.assertEqual((row['on_revision'], row['actor'], row['surface']), (2, 'owner', 'talk'))


if __name__ == '__main__':
    unittest.main()
