"""The proposal log (machine/store/proposals.py): a to-do's title, text and next action were overwritten by every run,
and nothing said which version the owner had in front of them. Now each version stays as it was, "shown" is its own
record apart from "made", a to-do that was not made keeps the reason that was visible, and every way to delete reaches
the log."""
import json
import os
import re
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine import message_seal
from machine import talk_live
import test_graph as tg
from machine import work_removal
from machine.store import proposals
from pinned import pinned

ROOT = Path(__file__).resolve().parent.parent
NOW = '2026-11-10T10:00:00+00:00'
TABLES = ('proposal_revisions', 'proposal_evidence')


def mail(source_id, text='Could you send the pricing?', account='work'):
    return {'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': NOW, 'title': 'Pricing', 'body': text,
            'deleted': False, 'metadata': {'from': 'Sam <sam@example.com>', 'thread_id': 't-' + source_id, 'labels': ['INBOX']}}


def draft(body, revision):
    return {'kind': 'email', 'label': 'Reply to Sam', 'to': ['sam@example.com'], 'to_name': 'Sam', 'from': 'me@example.com',
            'subject': 'Re: Pricing', 'body': body, 'account_id': 'work', 'revision': revision}


def words(path):
    """Every value of every column of the log, as one text."""
    with sqlite3.connect(path) as db:
        return json.dumps([list(map(str, r)) for t in (*TABLES, 'draft_seen') for r in db.execute(f'SELECT * FROM {t}')])


class Case(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        clock = pinned(NOW)
        self.pin = clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, {'accounts': []}
        self.store.commit_page('work', {}, [mail('one'), mail('two')])

    def todo(self, key='task', title='Send Sam the pricing', events=(1,)):
        sid = self.store.suggest(key, title, 'Sam asked for the pricing. I can draft it.', list(events))['id']
        self.store.decide(sid, 'accept', '', 'click-' + key, 'dashboard')
        return sid

    def history(self, sid):
        with self.store.connect() as db:
            return proposals.history(db, sid)

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute(sql, args)]


class Revisions(Case):
    def test_three_drafts_are_three_readable_revisions_and_the_to_do_shows_the_newest(self):
        sid = self.todo()
        for n in (1, 2, 3):
            self.pin.move(minutes=5)
            self.store.prepare(sid, f'Draft {n} is ready.', next_action=draft(f'Hi Sam, version {n}.', f'r{n}'))
        history = self.history(sid)
        self.assertEqual([h['id'] for h in history], [f'{sid}#{n}' for n in (1, 2, 3, 4)])  # as first proposed, then each draft
        self.assertEqual([h['body'] for h in history], ['Sam asked for the pricing. I can draft it.'] + [f'Draft {n} is ready.' for n in (1, 2, 3)])
        self.assertEqual([h['next_action'] and h['next_action']['body'] for h in history], [None] + [f'Hi Sam, version {n}.' for n in (1, 2, 3)])
        self.assertEqual([h['drafts'] for h in history], [[], ['r1'], ['r2'], ['r3']])
        self.assertEqual([h['made_by'] for h in history], ['feature', 'preparation', 'preparation', 'preparation'])
        self.assertTrue(all(h['title'] == 'Send Sam the pricing' and h['evidence'] == [[1, 1]] and h['said_by'] == 'machine' for h in history))
        self.assertEqual(len({h['made_at'] for h in history}), 4)
        now = self.rows('SELECT body,next_action FROM suggestions WHERE id=?', sid)[0]
        self.assertEqual((now['body'], json.loads(now['next_action'])['body']), (history[-1]['body'], history[-1]['next_action']['body']))

    def test_a_retry_adds_nothing_and_back_to_earlier_words_is_a_new_revision(self):
        sid = self.todo()
        a, b = draft('Hi Sam, A.', 'ra'), draft('Hi Sam, B.', 'rb')
        self.store.prepare(sid, 'A is ready.', next_action=a)
        self.assertTrue(self.store.prepare(sid, 'A is ready.', next_action=a)['replayed'])
        self.assertEqual(len(self.history(sid)), 2)
        self.store.prepare(sid, 'B is ready.', next_action=b)
        self.store.prepare(sid, 'A is ready.', next_action=a)
        self.assertEqual([h['body'] for h in self.history(sid)][1:], ['A is ready.', 'B is ready.', 'A is ready.'])

    def test_the_same_words_from_another_run_or_in_another_to_do_are_their_own_revisions(self):
        first, second = self.todo(), self.todo('other', 'Send Sam the pricing', events=(2,))
        with self.store.connect() as db:
            one = proposals.note(db, first, 'preparation', run='run-1')
            self.assertEqual(proposals.note(db, first, 'preparation', run='run-1'), one)  # the same run again
            two = proposals.note(db, first, 'preparation', run='run-2')
        self.assertEqual((one, two), (2, 3))
        runs = [h['run'] for h in self.history(first)]
        self.assertEqual(runs[-2:], ['run-1', 'run-2'])
        mine, theirs = self.history(first)[0], self.history(second)[0]
        self.assertEqual((mine['title'], mine['body']), (theirs['title'], theirs['body']))
        self.assertNotEqual(mine['id'], theirs['id'])
        self.assertEqual((mine['evidence'], theirs['evidence']), ([[1, 1]], [[2, 1]]))

    def test_a_revision_is_never_rewritten(self):
        sid = self.todo()
        with self.store.connect() as db:
            same = dict(db.execute('SELECT * FROM proposal_revisions WHERE id=?', (sid + '#1',)).fetchone())
            self.assertFalse(proposals.record(db, same))  # the same revision again: no second row, no error
            with self.assertRaises(proposals.ProposalConflict):
                proposals.record(db, {**same, 'body': 'Other words under the same id.'})
            with self.assertRaises(proposals.ProposalConflict):
                proposals.record(db, {**same, 'title': 'Another title'})
        self.assertEqual([h['body'] for h in self.history(sid)], ['Sam asked for the pricing. I can draft it.'])

    def test_what_a_revision_rested_on_is_rows_with_the_version_read_then(self):
        sid = self.todo(events=(1, 2))
        self.store.commit_page('work', {}, [mail('one', 'Could you send the new pricing instead?')])  # the message changed after
        self.store.prepare(sid, 'Draft is ready.', next_action=draft('Hi Sam.', 'r1'))
        rows = self.rows('SELECT suggestion_id,revision,event_id,event_version FROM proposal_evidence ORDER BY revision,event_id')
        self.assertEqual([tuple(r.values()) for r in rows], [(sid, 1, 1, 1), (sid, 1, 2, 1), (sid, 2, 1, 2), (sid, 2, 2, 1)])
        with self.store.connect() as db:
            columns = {t: {r[1]: r[2] for r in db.execute(f'PRAGMA table_info({t})')} for t in TABLES}
            lists = [(t, c) for t in TABLES for c in columns[t] if c not in proposals.WORDS
                     and db.execute(f"SELECT 1 FROM {t} WHERE substr({c},1,1) IN ('[','{{')").fetchone()]
        self.assertEqual(lists, [])  # a reference is a row with an id and a version, never a JSON list
        self.assertEqual((columns['proposal_revisions']['run_id'], columns['proposal_revisions']['attempt']), ('TEXT', 'INTEGER'))

    def test_a_review_that_brings_a_to_do_up_to_date_keeps_how_it_read_before(self):
        sid = self.store.suggest('task', 'Send Sam the pricing', 'Sam asked for the pricing.', [1])['id']
        self.store.suggest('task', 'Send Sam the new pricing', 'Sam asked again, for the new prices.', [1, 2], match=True)
        history = self.history(sid)
        self.assertEqual([(h['title'], h['evidence']) for h in history],
                         [('Send Sam the pricing', [[1, 1]]), ('Send Sam the new pricing', [[1, 1], [2, 1]])])

    def test_an_owner_edit_is_a_revision_said_by_the_owner(self):
        sid = self.todo()
        self.store.prepare(sid, 'Draft is ready.', next_action=draft('Hi Sam, here it is.', 'r1'))
        self.store.revise_draft(sid, 'r1', 'dashboard', body='Hi Sam, here it is, as promised.')
        last = self.history(sid)[-1]
        self.assertEqual((last['made_by'], last['said_by'], last['next_action']['body']), ('owner_edit', 'owner', 'Hi Sam, here it is, as promised.'))
        self.assertEqual(self.history(sid)[-2]['next_action']['body'], 'Hi Sam, here it is.')

    def test_a_writer_with_no_hook_is_caught_before_the_next_overwrite_and_at_a_decision(self):
        sid = self.todo()
        with self.store.connect() as db:  # as code with no hook of its own writes a to-do
            db.execute("UPDATE suggestions SET body='Written by a path with no hook.' WHERE id=?", (sid,))
        self.store.prepare(sid, 'Draft is ready.', next_action=draft('Hi Sam.', 'r1'))
        history = self.history(sid)
        self.assertEqual([h['body'] for h in history][1:], ['Written by a path with no hook.', 'Draft is ready.'])
        self.assertEqual((history[1]['made_by'], history[1]['said_by'], history[1]['made_at']), ('unattributed', 'unknown', None))
        self.assertEqual(history[1]['evidence'], [[1, None]])  # logged after the fact: which reading it rested on is not known
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET body='Changed again, unhooked.' WHERE id=?", (sid,))
        self.store.decide(sid, 'reject', '', 'click-no', 'dashboard')
        self.assertEqual(self.history(sid)[-1]['body'], 'Changed again, unhooked.')  # what the decision was about

    def test_off_logs_nothing_and_deletion_still_reaches_what_was_kept(self):
        sid = self.todo()
        off = machine_main.Store(self.store.path)
        off.config = {**getattr(off, 'config', {}), 'keep_proposals': False}
        off.prepare(sid, 'Draft is ready.', next_action=draft('Hi Sam.', 'r1'))
        self.assertEqual(len(self.history(sid)), 1)
        with off.connect() as db:
            self.assertFalse(proposals.on(db))
            self.assertEqual(proposals.presented(db, sid, 'r1'), 0)
            off.exclude_sources(db, 'work', ['one'])
        self.assertEqual([(h['gap'], h['title'], h['body']) for h in self.history(sid)], [('redacted', None, None)])

    def test_an_old_database_gets_the_tables_and_its_to_dos_are_logged_from_then_on(self):
        sid = self.todo()
        with sqlite3.connect(self.store.path) as db:
            for table in TABLES:
                db.execute(f'DROP TABLE {table}')
            db.execute('ALTER TABLE draft_seen RENAME TO seen_now')  # and draft_seen as it was before it named a revision
            db.execute('CREATE TABLE draft_seen(suggestion_id TEXT NOT NULL, revision TEXT NOT NULL, digest TEXT NOT NULL, '
                       'seen_at INTEGER NOT NULL, PRIMARY KEY(suggestion_id, revision, digest))')
            db.execute("INSERT INTO draft_seen VALUES(?,'r0','abc',5)", (sid,))
            db.execute('DROP TABLE seen_now')
        store = machine_main.Store(self.store.path)
        with store.connect() as db:
            self.assertEqual(proposals.history(db, sid), [])
        store.prepare(sid, 'Draft is ready.', next_action=draft('Hi Sam.', 'r1'))
        with store.connect() as db:
            history = proposals.history(db, sid)
        self.assertEqual([(h['made_by'], h['body']) for h in history],
                         [('unattributed', 'Sam asked for the pricing. I can draft it.'), ('preparation', 'Draft is ready.')])
        self.assertEqual([tuple(r) for r in sqlite3.connect(store.path).execute('SELECT * FROM draft_seen')], [(sid, 'r0', 'abc', 5, 0, 'draft_on_screen', None, 1)])
        with store.connect() as db:
            self.assertTrue(talk_live.seen(db, sid, 'r0', 'abc'))  # what was seen before still counts


class Shown(Case):
    def seen(self, sid, action):
        return self.app.action('draft_seen', {'suggestion_id': sid, 'revision': action['revision'], 'to': action['to'], 'subject': action['subject'],
                                              'body': action['body']}, owner_dashboard=True)

    def test_made_is_not_shown_and_only_the_draft_on_screen_is_marked(self):
        sid = self.todo()
        first, second = draft('Hi Sam, first.', 'r1'), draft('Hi Sam, second.', 'r2')
        self.store.prepare(sid, 'Draft is ready.', next_action=first)
        self.assertEqual({h['shown_state'] for h in self.history(sid)}, {'unknown'})  # made and sent to the page: no proof of a reader
        self.assertEqual(self.seen(sid, {**first, 'body': 'Not what is there'}), {'ok': False})
        self.assertEqual({h['shown_state'] for h in self.history(sid)}, {'unknown'})
        self.assertEqual(self.seen(sid, first), {'ok': True})
        self.pin.move(minutes=3)
        self.assertEqual(self.seen(sid, first), {'ok': True})
        self.store.prepare(sid, 'A new draft is ready.', next_action=second)
        history = self.history(sid)
        self.assertEqual([h['shown_state'] for h in history], ['unknown', 'shown', 'unknown'])
        self.assertEqual(self.seen(sid, first), {'ok': False})  # the page still held the old draft: not the newest revision's
        self.assertEqual([h['shown_state'] for h in self.history(sid)], ['unknown', 'shown', 'unknown'])
        shown = history[1]['shown']
        self.assertEqual([(s['signal'], s['surface'], s['draft_revision'], s['times']) for s in shown], [('draft_on_screen', 'dashboard', 'r1', 2)])
        self.assertLessEqual(shown[0]['first_at'], shown[0]['last_at'])

    def test_a_draft_read_aloud_is_its_own_signal_and_no_seen_draft_for_the_screen(self):
        sid = self.todo()
        self.store.prepare(sid, 'Draft is ready.', next_action=draft('Hi Sam.', 'r1'))
        with self.store.connect() as db:
            self.assertEqual(proposals.presented(db, sid, 'r9'), 0)  # a draft no revision holds
            shown = proposals.presented(db, sid, 'r1')
            self.assertEqual(shown, 2)
            talk_live.saw(db, sid, 'r1', 'digest', 5, shown, 'draft_read_aloud')
            self.assertFalse(talk_live.seen(db, sid, 'r1', 'digest'))  # heard in one conversation is not seen on screen
        self.assertEqual([(s['signal'], s['surface']) for s in self.history(sid)[1]['shown']], [('draft_read_aloud', 'talk')])

    def test_talk_reading_a_draft_out_marks_it(self):
        source = (ROOT / 'machine/app/talk.py').read_text(encoding='utf-8')
        heard = source.index('heard = self.talk.heard(')
        self.assertIn("shown, 'draft_read_aloud')", source[heard:heard + 500])


class NotMade(Case):
    def test_a_refused_to_do_keeps_what_was_proposed_and_the_answer_it_got(self):
        self.app.config = {'accounts': [{'id': 'work', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com'}]}
        with mock.patch.object(type(self.store), 'suggest', side_effect=ValueError('This to-do names nobody to send it to')):
            with self.assertRaises(ValueError):
                self.app.action('suggest', {'title': 'Send the pricing', 'body': 'I can draft it.', 'event_ids': [1], 'dedupe_key': 'k'})
        row = self.rows("SELECT * FROM proposal_revisions WHERE state='not_made'")
        self.assertEqual(len(row), 1)
        self.assertEqual((row[0]['title'], row[0]['body'], row[0]['reason'], row[0]['reason_kind'], row[0]['suggestion_id']),
                         ('Send the pricing', 'I can draft it.', 'This to-do names nobody to send it to', 'refused', None))
        self.assertEqual([tuple(r.values()) for r in self.rows('SELECT event_id,event_version FROM proposal_evidence WHERE proposal_id=?', row[0]['id'])], [(1, 1)])

    def test_a_review_keeps_its_whole_line_on_why_there_is_no_to_do(self):
        claim = self.store.begin_analysis(['work'])
        ids = [1, 2]
        why = 'A newsletter with nothing to answer. ' + 'It lists prices that changed last month. ' * 8
        self.assertGreater(len(why), 200)  # the review's own summary keeps a short form
        self.store.finish_analysis(claim['analysis_id'], 'Nothing new.', no_todo=[{'event_id': ids[0], 'why': why}, {'event_id': 999, 'why': 'not in this review'}],
                                   replies=[{'event_id': ids[1], 'why': 'They only said thanks.'}])
        rows = self.rows("SELECT * FROM proposal_revisions WHERE state='not_made' ORDER BY reason_kind")
        rested = {r['proposal_id']: (r['event_id'], r['event_version']) for r in self.rows('SELECT * FROM proposal_evidence')}
        self.assertEqual([(r['reason_kind'], r['reason'], rested[r['id']]) for r in rows],
                         [('no_reply', 'They only said thanks.', (ids[1], 1)), ('no_todo', ' '.join(why.split()), (ids[0], 1))])
        self.assertTrue(all(r['run_id'] == str(claim['analysis_id']) and r['title'] is None for r in rows))

    def test_no_column_holds_a_models_hidden_reasoning(self):
        with self.store.connect() as db:
            columns = {r[1] for t in TABLES for r in db.execute(f'PRAGMA table_info({t})')}
        self.assertEqual({c for c in columns if re.search('reasoning|thinking|thought|scratch|chain', c)}, set())
        self.assertEqual(columns & {'reason', 'title', 'body', 'next_action'}, {'reason', 'title', 'body', 'next_action'})  # the visible words only


class Sealed(unittest.TestCase):
    def test_the_words_are_sealed_at_rest_and_read_back_as_they_were(self):
        with mock.patch.dict(os.environ):
            os.environ.pop('MESSAGE_PROTECTION_TEST', None)
            temp = tempfile.TemporaryDirectory()
            self.addCleanup(temp.cleanup)
            store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)
            store.commit_page('work', {}, [mail('one')])
            sid = store.suggest('task', 'Zanzibarquill title', 'Zanzibarquill text.', [1])['id']
            store.decide(sid, 'accept', '', 'click', 'dashboard')
            store.prepare(sid, 'Zanzibarquill draft is ready.', next_action=draft('Hi Sam, Zanzibarquill.', 'r1'))
            with store.connect() as db:
                proposals.refused(db, {'title': 'Zanzibarquill refused', 'body': 'x', 'event_ids': [1]}, ValueError('Zanzibarquill reason'))
                history = proposals.history(db, sid)
                kinds = [r[0] for r in db.execute("SELECT json_extract(next_action,'$.kind') FROM proposal_revisions WHERE next_action IS NOT NULL")]
            self.assertEqual([h['body'] for h in history], ['Zanzibarquill text.', 'Zanzibarquill draft is ready.'])
            self.assertEqual(history[1]['next_action']['body'], 'Hi Sam, Zanzibarquill.')
            self.assertEqual(kinds, ['email'])  # the kind stays plain, as on the to-do itself
            self.assertNotIn('Zanzibarquill', words(store.path))
            sealed = {(t, c) for t, cs in message_seal.DERIVED.items() for c in cs} | {(t, c) for t, c, _ in message_seal.DERIVED_JSON}
            self.assertTrue({('proposal_revisions', c) for c in proposals.WORDS} <= sealed)
            with store.connect() as db:  # and a sealed revision loses its words like any other
                store.exclude_sources(db, 'work', ['one'])
                self.assertEqual({(h['gap'], h['body']) for h in proposals.history(db, sid)}, {('redacted', None)})


class Deletion(unittest.TestCase):
    """Deletion wins: each way the owner (or a company) removes something, run on a Machine whose log holds it."""
    MARK = 'Quillfeather'  # in every word the deleted thing put in the log
    PATHS = (('Delete permanently', 'person'), ('Forget', 'fact'), ('an exclusion', 'excluded'), ('Work Fleet removal', 'work_fleet'),
             ('account deletion', 'account'))

    def machine(self, accounts=('work',)):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        for account in accounts:
            store.commit_page(account, {}, [mail(account + '-1', f'{self.MARK} wrote this.', account), mail(account + '-2', 'Another matter.', account)])
        with store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        return store

    def fill(self, store, source, key='task'):
        """A to-do resting on `source` with two drafts, one of them shown, and a line on why another got no to-do."""
        sid = store.suggest(key, f'Answer {self.MARK}', f'{self.MARK} asked for a quote.', [self.ids[source]])['id']
        store.decide(sid, 'accept', '', 'click-' + key, 'dashboard')
        store.prepare(sid, f'Draft for {self.MARK} is ready.', next_action=draft(f'Hi {self.MARK}, first.', 'r1'))
        with store.connect() as db:
            talk_live.saw(db, sid, 'r1', 'digest', 5, proposals.presented(db, sid, 'r1'))
        store.prepare(sid, f'New draft for {self.MARK}.', next_action=draft(f'Hi {self.MARK}, second.', 'r2'))
        with store.connect() as db:
            proposals.refused(db, {'title': f'Call {self.MARK}', 'body': 'x', 'event_ids': [self.ids[source]]}, ValueError(f'{self.MARK} has no number'))
        self.assertIn(self.MARK, words(store.path))
        return sid

    def person(self):
        tg.Graph.setUp(self)
        lee = tg.mail(3, f'Lee {self.MARK} <lee@globex.com>', 'sam@acme.com', title=f'Quote for Lee {self.MARK}')
        ann = tg.mail(1, 'Ann Doe <ann@hooli.example>', 'sam@acme.com', title='Planning')
        tg.Graph.add(self, lee, ann)
        tg.Graph.build(self)
        self.ids = dict(zip(('lee', 'ann'), tg.Graph.ids(self, [lee['source_id'], ann['source_id']])))
        sid = self.fill(self.store, 'lee')
        with self.store.connect() as db:  # no evidence of theirs, but it names them
            proposals.refused(db, {'title': 'Plan with Ann', 'body': 'x', 'event_ids': [self.ids['ann']]}, ValueError(f'Lee {self.MARK} already did this'))
            proposals.refused(db, {'title': 'Plan with Ann', 'body': 'Ann asked.', 'event_ids': [self.ids['ann']]}, ValueError('Ann has it'))
        self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        return self.store.path, {'redacted': 5, 'kept': ['Ann has it'], 'todo': sid}

    def fact(self):
        store = self.machine()
        store.suggest('task', 'Send the pricing', 'They asked for it.', [self.ids['work-2']])
        said = f'{self.MARK} prefers short replies'
        store.remember_fact(said, 'webchat-said:1', said=True, quote=said, said_text=said)
        with store.connect() as db:
            fact_id = db.execute('SELECT id FROM facts').fetchone()['id']
        before = words(store.path)
        store.forget_fact(fact_id)
        self.assertNotIn(self.MARK, before)  # the log never copies a learned fact, so Forget has nothing left to reach
        return store.path, {'redacted': 0, 'kept': []}

    def excluded(self):
        store = self.machine()
        sid = self.fill(store, 'work-1')
        other = store.suggest('other', 'Another to-do', 'About another matter.', [self.ids['work-2']])['id']
        with store.connect() as db:
            store.exclude_sources(db, 'work', ['work-1'], reason='owner_exclude_rule')
            self.assertEqual(len(proposals.history(db, other)), 1)
            self.assertIsNone(proposals.history(db, other)[0]['gap'])
        return store.path, {'redacted': 4, 'kept': [], 'todo': sid}

    def work_fleet(self):
        accounts = [{'id': 'acme-gmail', 'service': 'gmail', 'email': 'alex@acme.com', 'boundary': 'work:Acme'},
                    {'id': 'personal-gmail', 'service': 'gmail', 'email': 'alex@gmail.com', 'boundary': 'personal:me'}]
        store = self.machine(('acme-gmail', 'personal-gmail'))
        folder = Path(store.path).parent
        path = folder / 'config.json'
        path.write_text(json.dumps({'database': str(store.path), 'accounts': accounts, 'credentials': {}}))
        work = self.fill(store, 'acme-gmail-1', 'work')
        mixed = store.suggest('mixed', f'Tell {self.MARK}', f'{self.MARK} and a personal matter.', [self.ids['acme-gmail-2'], self.ids['personal-gmail-2']])['id']
        home = store.suggest('home', 'A personal to-do', 'Nothing of the company.', [self.ids['personal-gmail-2']])['id']
        work_removal.remove(path, ['acme.com'], ['Acme'], restart=lambda: None, store=store)
        with store.connect() as db:
            self.assertEqual(proposals.history(db, work), [])  # the to-do left, and its revisions with it
            self.assertEqual([h['gap'] for h in proposals.history(db, mixed)], ['redacted'])  # it stays; what rested on their mail loses its words
            self.assertEqual([(h['gap'], h['title']) for h in proposals.history(db, home)], [(None, 'A personal to-do')])
            self.assertEqual(db.execute("SELECT COUNT(*) FROM proposal_revisions WHERE state='not_made' AND gap_state IS NULL").fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM draft_seen WHERE suggestion_id=?', (work,)).fetchone()[0], 0)
        for copy in folder.glob('work-removal-backups/*/events.sqlite'):  # the safety copy, pruned after a week (work_removal.prune)
            copy.unlink()
        return store.path, None

    def account(self):
        store = self.machine()
        self.fill(store, 'work-1')
        folder = Path(store.path).parent
        holding = sorted(p.name for p in folder.rglob('*') if p.is_file() and self.MARK.encode() in p.read_bytes())
        self.assertTrue(holding)
        self.assertTrue(all(name.startswith('events.sqlite') for name in holding), holding)  # the log is in the database and nowhere else
        for p in folder.glob('events.sqlite*'):  # deleting the account deletes the database
            p.unlink()
        return None, None

    def test_every_way_to_delete_reaches_the_log(self):
        for name, path in self.PATHS:
            with self.subTest(deleted_by=name):
                database, expect = getattr(self, path)()
                if database is None:
                    continue
                left = words(database)
                self.assertNotIn(self.MARK, left, f'{name} left words in the proposal log')
                if expect is None:
                    continue
                with sqlite3.connect(database) as db:
                    db.row_factory = sqlite3.Row
                    rows = [dict(r) for r in db.execute('SELECT * FROM proposal_revisions')]
                    rested = {r[0] for r in db.execute('SELECT proposal_id FROM proposal_evidence')}
                gone = [r for r in rows if r['gap_state'] == 'redacted']
                self.assertEqual(len(gone), expect['redacted'])
                for r in gone:  # a marker with its place and times, and not a word
                    self.assertEqual([r[k] for k in ('title', 'body', 'next_action', 'reason')], [None] * 4)
                    self.assertTrue(r['logged_at'])
                    self.assertNotIn(r['id'], rested)
                self.assertEqual(sorted(r['reason'] for r in rows if not r['gap_state'] and r['reason']), expect['kept'])
                with machine_main.Store(database).connect() as db:
                    if expect.get('todo'):
                        self.assertEqual({h['shown_state'] for h in proposals.history(db, expect['todo'])}, {'unknown'})


class NothingElseReadsIt(unittest.TestCase):
    """Old versions reach no search and no sharing. The knowledge export carries them through history() only, and a
    connected AI reads them through experience_records' privacy-safe helpers (tests/test_ai_experience.py). That nothing but its own module names the tables is checked over the whole repository in
    tests/test_architecture.py (ProposalLog)."""

    def test_the_knowledge_export_reads_it_through_history(self):
        from machine.export import coverage
        self.assertTrue(set(TABLES) <= set(coverage.EXPORTED))
        export = ROOT / 'machine/export'
        for path in export.glob('*.py'):
            if path.name not in ('coverage.py', 'inventory.py'):
                self.assertNotRegex(path.read_text(encoding='utf-8'), 'proposal_revisions|proposal_evidence', path.name)


if __name__ == '__main__':
    unittest.main()
