"""Delete data for one connection (machine/connection_data.py): what goes, what stays, a stop at any step, a restore, and the
owner's press. A temporary store with made-up data, no model call, nothing sent."""
import base64
import json
import os
import shutil
import tempfile
import threading
import types
import unittest
from pathlib import Path
from unittest import mock

import onboarding
import timeutil
from machine import actions, connection_data, grant_history, message_seal, names, work_removal
from machine.app import presses
from machine.app.connection_data import LOOK, ConnectionDataApp
from machine.chat_stores import telegram_store
from machine.backup import core as nightly_backup
from machine.fleet import left_accounts
import machine.main as machine_main
from machine.owner_error import OwnerError
from machine.knowledge import note_pages
from machine.runs import result_files
from machine.search import result_search
from machine.sources import gog_docs
from machine.store import cards as card_store, connections_left, facts, graph_history, inbox_areas, inbox_state, proposals, review_delivery

NOW = '2026-12-20T10:00:00+00:00'
OLD = {'id': 'old-mail', 'service': 'gmail', 'email': 'sam@old.example', 'boundary': 'work:Old', 'transport': 'gog'}
HOME = {'id': 'home-mail', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal:me', 'transport': 'gog'}


def mail(account, n, text='', kind='gmail.message'):
    return {'account_id': account, 'source_id': f'{account}-{n}', 'kind': kind, 'occurred_at': NOW, 'title': f'Title {n} {text}',
            'body': f'word{account.replace("-", "")}{n} {text}', 'metadata': {'thread_id': f'thread-{account}-{n}'}, 'deleted': False}


class Data(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.addCleanup(shutil.rmtree, nightly_backup.folder(self.dir / 'events.sqlite'), True)
        self.space = self.dir / 'workspace'
        patch = mock.patch.object(connection_data, 'WORKSPACE', self.space)
        patch.start()
        self.addCleanup(patch.stop)
        self.path = self.dir / 'config.json'
        self.path.write_text(json.dumps({'database': str(self.dir / 'events.sqlite'), 'accounts': [OLD, HOME], 'credentials': {}}))
        self.config = json.loads(self.path.read_text())
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.store.commit_page('old-mail', {'cursor': 'o'}, [mail('old-mail', n) for n in range(1, 8)])
        self.store.commit_page('home-mail', {'cursor': 'h'}, [mail('home-mail', n) for n in range(1, 4)])
        self.store.commit_page('old-mail', {'cursor': 'o'}, [mail('old-mail', 'typed', kind='owner.card')], record_sync=False)
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            for card, events, accounts in (('gone', ['old-mail-1', 'old-mail-2'], ['old-mail']), ('mixed', ['old-mail-3', 'home-mail-1'], ['old-mail', 'home-mail']),
                                           ('typed', ['old-mail-typed'], ['old-mail']), ('typed-and-mail', ['old-mail-typed', 'old-mail-4'], ['old-mail']),
                                           ('home', ['home-mail-2'], ['home-mail'])):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,'pending',?)",
                           (card, card, card, card, json.dumps([self.ids[e] for e in events]), json.dumps(accounts), NOW))
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,'approve','','dashboard',?)", ('d-' + card, card, NOW))
                db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at) VALUES(?,?,?,?)", (f'learned on {card}', 'd-' + card, card, NOW))
            db.execute("INSERT INTO analyses(id,status,started_at,items) VALUES('r1','complete',?,?)",
                       (NOW, json.dumps([{'id': self.ids['old-mail-1']}, {'id': self.ids['home-mail-1']}])))

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def disconnect(self):
        onboarding.disconnect(self.path, 'old-mail')
        self.config = json.loads(self.path.read_text())

    def ask(self):
        with self.store.connect() as db:
            account = next(a for a in connections_left.left(db, self.config) if a['id'] == 'old-mail')
        return connection_data.ask(self.path, self.config, [account], connections_left.card(account))

    def run_it(self, stop=None):
        return connection_data.run(self.store, self.path, self.config, connections_left.items(self.config)[0], stop)

    def assertGone(self):
        self.assertEqual(sorted(r[0] for r in self.rows('SELECT source_id FROM events')), ['home-mail-1', 'home-mail-2', 'home-mail-3', 'old-mail-typed'])
        self.assertEqual({r[0]: (json.loads(r[1]), json.loads(r[2])) for r in self.rows('SELECT id,event_ids,account_ids FROM suggestions')},
                         {'mixed': ([self.ids['home-mail-1']], ['home-mail']), 'home': ([self.ids['home-mail-2']], ['home-mail']),
                          'typed': ([self.ids['old-mail-typed']], ['old-mail']), 'typed-and-mail': ([self.ids['old-mail-typed']], ['old-mail'])})
        self.assertEqual(sorted(r[0] for r in self.rows('SELECT text FROM facts')), ['learned on ' + c for c in ('home', 'mixed', 'typed', 'typed-and-mail')])
        self.assertEqual(sorted(r[0] for r in self.rows('SELECT id FROM decisions')), ['d-home', 'd-mixed', 'd-typed', 'd-typed-and-mail'])
        self.assertEqual(self.rows("SELECT account_id FROM checkpoints WHERE account_id='old-mail'"), [])
        self.assertEqual(self.rows("SELECT rowid FROM event_search WHERE event_search MATCH 'wordoldmail3'"), [])
        self.assertEqual(json.loads(self.rows('SELECT items FROM analyses')[0][0]),
                         [{'id': self.ids['old-mail-1'], 'excluded': 'disconnected'}, {'id': self.ids['home-mail-1']}])


class WhatGoes(Data):
    def test_the_question_says_what_goes_and_what_stays(self):
        with self.store.connect() as db:
            self.assertEqual(connection_data.counts(db, ['old-mail']), {'messages': 7, 'todos': 1, 'kept': 2, 'learned': 1})
            self.assertEqual(connection_data.counts(db, ['nobody']), {'messages': 0, 'todos': 0, 'kept': 0, 'learned': 0})

    def test_what_rests_only_on_it_goes_and_the_rest_stays_without_it(self):
        self.disconnect()
        self.ask()
        self.assertEqual(self.run_it(), {'messages': 7, 'todos': 1})
        self.assertGone()
        self.assertEqual(connections_left.items(self.config), [])
        self.assertNotIn('left_accounts', json.loads(self.path.read_text()))
        with self.store.connect() as db:
            self.assertEqual(connections_left.left(db, self.config), [])

    def test_the_safety_copy_has_all_of_it_and_the_connection(self):
        self.disconnect()
        item = self.ask()
        self.run_it()
        copy = self.dir / 'work-removal-backups' / item['copy']
        self.assertEqual({p.name for p in copy.iterdir()} >= {'config.json', 'events.sqlite'}, True)
        self.assertEqual({p.stat().st_mode & 0o77 for p in copy.iterdir()}, {0})
        with machine_main.Store(copy / 'events.sqlite').connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE account_id='old-mail'").fetchone()[0], 8)

    def test_what_a_work_fleet_was_allowed_stays(self):
        self.disconnect()
        with self.store.connect() as db:
            grant_history.ensure(db)
            columns = {r[1]: r for r in db.execute('PRAGMA table_info(grant_history)')}
            row = {'at': NOW, 'target_kind': 'fleet', 'target_id': 'fl_' + 'a' * 16, 'setting': 'scope:mail'}
            for name, info in columns.items():
                if name not in row and info[3] and info[4] is None and not info[5]:
                    row[name] = 'x'
            db.execute(f"INSERT INTO grant_history({','.join(row)}) VALUES({','.join('?' * len(row))})", list(row.values()))
        self.ask()
        self.run_it()
        self.assertEqual(self.rows("SELECT target_id FROM grant_history WHERE target_kind='fleet'"), [('fl_' + 'a' * 16,)])


    def learned(self):
        return sorted(r[0] for r in self.rows('SELECT text FROM facts WHERE removed_at IS NULL'))

    def test_a_fact_the_owner_said_elsewhere_too_stays_and_rests_there(self):
        """Said again on a to-do that stays (or in a chat): it goes only with the last place it was said."""
        text = 'Kim prefers calls in the morning'
        with self.store.connect() as db:
            for sid in ('gone', 'home'):
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,'note',?,'dashboard',?)",
                           ('n-' + sid, sid, f'Note: {text}.', NOW))
        with mock.patch.object(self.store, 'forgotten_again', return_value=None):
            for sid in ('gone', 'home'):
                fact = self.store.remember_fact(text, 'n-' + sid, quote=text)['id']
        self.assertEqual(self.rows('SELECT decision_id FROM facts WHERE id=?', fact), [('n-gone',)])
        with self.store.connect() as db:
            self.assertEqual(connection_data.counts(db, ['old-mail'])['learned'], 1)  # not this one
        self.disconnect()
        self.ask()
        self.run_it()
        self.assertEqual(self.rows('SELECT decision_id,suggestion_id,quote,removed_at FROM facts WHERE id=?', fact), [('n-home', 'home', None, None)])

    def test_a_fact_said_again_only_on_what_goes_goes(self):
        with self.store.connect() as db:
            fact = db.execute("SELECT id FROM facts WHERE text='learned on gone'").fetchone()[0]
            facts.said_again(db, fact, 'd-gone', 'gone')
        self.disconnect()
        self.ask()
        self.run_it()
        self.assertEqual(self.rows('SELECT 1 FROM facts WHERE id=?', fact), [])
        self.assertEqual(self.rows('SELECT 1 FROM fact_said'), [])

    def said_in(self, text, *events, **values):
        """A fact from the owner's messages, by the first of these; the others say it too."""
        with self.store.connect() as db:
            fact = facts.history_fact(db, text, False, False, self.ids[events[0]], '2026-12-20', 'their words', 'work')
            db.execute('INSERT OR REPLACE INTO learning_state(key,value) VALUES(?,?)', (f'{facts.EVIDENCE}:{fact}', json.dumps([self.ids[e] for e in events])))
            for name, value in values.items():
                db.execute(f'UPDATE facts SET {name}=? WHERE id=?', (value, fact))
        return fact

    def test_a_fact_stays_only_while_a_message_or_decision_that_stays_says_it(self):
        """What is left counts, not that it was once said again: a time says nothing about where."""
        both = self.said_in('Kim starts at ten on Mondays', 'old-mail-1', 'home-mail-3')
        self.said_in('Kim signs contracts on paper', 'old-mail-1', 'old-mail-2', confirmed_at=NOW)
        decided = self.said_in('Kim wants invoices in euros', 'old-mail-5')
        kept = self.said_in('Kim never works on Friday', 'old-mail-6', kept_at=NOW)
        with self.store.connect() as db:
            facts.said_again(db, decided, 'd-home', 'home')
            todo = {r[1]: r[0] for r in db.execute('SELECT id,text FROM facts')}['learned on gone']
            db.execute('UPDATE facts SET confirmed_at=? WHERE id=?', (NOW, todo))  # again in a message on the connection that stays
            db.execute('INSERT INTO learning_state(key,value) VALUES(?,?)', (f'{facts.EVIDENCE}:{todo}', json.dumps([self.ids['old-mail-7'], self.ids['home-mail-3']])))
            self.assertEqual(connection_data.counts(db, ['old-mail'])['learned'], 1)
        self.disconnect()
        self.ask()
        self.run_it()
        there = f"history:2026-12-20:{self.ids['home-mail-3']}"
        self.assertEqual({r[0]: r[1:] for r in self.rows('SELECT id,decision_id,suggestion_id,source,quote FROM facts WHERE id IN (?,?,?,?)', both, decided, kept, todo)},
                         {both: (there, None, 'history:email', None), todo: (there, None, 'history:email', None), decided: ('d-home', 'home', None, None), kept: ('kept', None, None, None)})
        self.assertNotIn('Kim signs contracts on paper', self.learned())

    def test_a_date_alone_keeps_nothing(self):
        """Said again before anything said where: it was only ever said on what goes."""
        with self.store.connect() as db:
            db.execute("UPDATE facts SET confirmed_at=? WHERE text='learned on gone'", (NOW,))
        self.disconnect()
        self.ask()
        self.run_it()
        self.assertNotIn('learned on gone', self.learned())

    def test_one_that_stood_for_others_gives_back_the_ones_that_stay(self):
        with self.store.connect() as db:
            fact = db.execute("SELECT id FROM facts WHERE text='learned on gone'").fetchone()[0]
            db.execute("UPDATE facts SET removed_at=?,merged_into=? WHERE text='learned on home'", (NOW, f'fact:{fact}'))
        self.disconnect()
        self.ask()
        self.run_it()
        self.assertEqual(self.learned(), ['learned on home', 'learned on mixed', 'learned on typed', 'learned on typed-and-mail'])

    def test_a_todo_that_stays_keeps_nothing_written_from_what_goes(self):
        draft = json.dumps({'kind': 'email', 'body': 'You wrote wordoldmail3', 'revision': 'r1'})
        with self.store.connect() as db:
            for sid in ('mixed', 'typed-and-mail', 'home'):
                db.execute("UPDATE suggestions SET body='They said wordoldmail3',next_action=?,handled_hint='wordoldmail3',status='prepared' WHERE id=?", (draft, sid))
            db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) "
                       "VALUES('e1','typed-and-mail','r0','r1','email','Before wordoldmail3','Mine','dashboard',?)", (NOW,))
            db.execute(result_files.SCHEMA)
            result_search.ensure(db)
            for sid in ('mixed', 'home'):
                n = db.execute("INSERT INTO result_files(suggestion_id,path,sha,size,mtime,seen_at,how) VALUES(?,?,'s',1,1,?,'saved')", (sid, sid + '.md', NOW)).lastrowid
                db.execute("INSERT INTO result_passages(file_id,seq,head,spot,text,hwords,words) VALUES(?,0,'','','wordoldmail3','','wordoldmail3')", (n,))
            proposals.ensure(db)
            db.execute("INSERT INTO proposal_revisions(id,suggestion_id,revision,state,made_by,said_by,logged_at,title,body) VALUES('p1','mixed',9,'pending','review','machine',?,'t','wordoldmail3')", (NOW,))
            note_pages.ensure(db)
            for n, (event, mine) in enumerate((('old-mail-3', None), ('old-mail-3', 'My words'), ('home-mail-1', None))):
                db.execute("INSERT INTO note_page_lines(note_id,key,pos,text,owner_text,event_id,by,created_at,updated_at) VALUES(1,?,?,'from the mail',?,?,'machine',?,?)",
                           (str(n), n, mine, self.ids[event], NOW, NOW))
        self.disconnect()
        self.ask()
        self.run_it()
        rows = {r[0]: r[1:] for r in self.rows('SELECT id,title,body,next_action,handled_hint,status FROM suggestions')}
        self.assertEqual(rows['mixed'], ('mixed', card_store.GONE, None, None, 'pending'))
        self.assertEqual((*rows['typed-and-mail'][:2], json.loads(rows['typed-and-mail'][2]), *rows['typed-and-mail'][3:]), ('typed-and-mail', card_store.GONE, json.loads(draft), None, 'prepared'))  # the draft is theirs now
        self.assertEqual(rows['home'], ('home', 'They said wordoldmail3', draft, 'wordoldmail3', 'prepared'))  # untouched
        self.assertEqual(self.rows('SELECT before_body,after_body FROM draft_edits'), [('Mine', 'Mine')])
        self.assertEqual(self.rows('SELECT f.suggestion_id FROM result_passages p JOIN result_files f ON f.id=p.file_id'), [('home',)])
        self.assertEqual(self.rows("SELECT title,body,gap_state FROM proposal_revisions WHERE id='p1'"), [(None, None, 'redacted')])
        self.assertEqual(self.rows('SELECT text,owner_text FROM note_page_lines ORDER BY pos'), [('', 'My words'), ('from the mail', None)])

    def test_only_the_very_draft_they_changed_or_approved_stays(self):
        """A later one says what went, however often they changed an earlier one."""
        draft = lambda r, **more: {'kind': 'email', 'body': 'They wrote wordoldmail3', 'revision': r, **more}
        cards = {'mixed': draft('r2'), 'typed': draft('r1', response_options={'alternative': {'body': 'wordoldmail4', 'revision': 'r8'}}),
                 'typed-and-mail': {'kind': 'menu', 'actions': [draft('r1'), draft('r3')]}}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET event_ids=? WHERE id='typed'", (json.dumps([self.ids['old-mail-typed'], self.ids['old-mail-5']]),))
            for sid, action in cards.items():
                db.execute("UPDATE suggestions SET next_action=?,status='prepared' WHERE id=?", (json.dumps(action), sid))
            for n, (sid, new, source) in enumerate((('mixed', 'r1', 'dashboard'), ('mixed', 'r2', 'agent'), ('typed-and-mail', 'r3', 'telegram'))):
                db.execute("INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_body,after_body,source,created_at) VALUES(?,?,'r0',?,'email','a','b',?,?)",
                           (f'e{n}', sid, new, source, NOW))
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,approval_id,source,rfc_message_id,created_at,updated_at) VALUES('j1','typed','r1','{}','sent','a1','dashboard','',?,?)", (NOW, NOW))
        self.disconnect()
        self.ask()
        self.run_it()
        rows = {r[0]: (r[1] and json.loads(r[1]), r[2]) for r in self.rows('SELECT id,next_action,status FROM suggestions')}
        self.assertEqual(rows['mixed'], (None, 'pending'))
        self.assertEqual(rows['typed'], (draft('r1'), 'prepared'))
        self.assertEqual(rows['typed-and-mail'], ({'kind': 'menu', 'actions': [draft('r3')]}, 'prepared'))
        self.assertEqual(self.rows('SELECT id FROM draft_edits ORDER BY id'), [('e0',), ('e2',)])

    def test_a_result_and_its_file_go_with_what_they_say(self):
        """One another to-do has too stays, and so does the index, without their lines."""
        root = self.space / 'memory/assistant'
        root.mkdir(parents=True)
        for name in ('gone', 'mixed', 'both', 'home'):
            (root / f'261220-{name}.md').write_text('They said wordoldmail3')
        (root / 'README.md').write_text(''.join(f'- 261220-{n}.md: a report\n' for n in ('gone', 'mixed', 'both', 'home')))
        link = 'Ready: memory/assistant/261220-{}.md'
        with self.store.connect() as db:
            db.execute(result_files.SCHEMA)
            db.execute("UPDATE suggestions SET body=? WHERE id='mixed'", (link.format('mixed') + ' and memory/assistant/README.md',))  # kept as no record: its text links it
            for sid, name in (('gone', 'gone'), ('mixed', 'both'), ('home', 'both'), ('home', 'home')):
                db.execute("INSERT INTO result_files(suggestion_id,path,sha,size,mtime,seen_at,how,text) VALUES(?,?,'s',1,1,?,'saved','They said wordoldmail3')",
                           (sid, f'memory/assistant/261220-{name}.md', NOW))
        self.disconnect()
        self.ask()
        self.run_it()
        self.assertEqual(sorted(p.name for p in root.iterdir()), ['261220-both.md', '261220-home.md', 'README.md'])
        self.assertEqual((root / 'README.md').read_text(), '- 261220-both.md: a report\n- 261220-home.md: a report\n')
        self.assertEqual({r[0] for r in self.rows('SELECT suggestion_id FROM result_files')}, {'home'})

    def test_a_page_loses_the_rows_read_from_what_goes(self):
        """machine/knowledge/page_gone.py, which every deleted message reaches; also what Undo keeps."""
        old, home = self.ids['old-mail-3'], self.ids['home-mail-1']
        block = {'key': 'q1', 'kind': 'table', 'find': 'quotes', 'title': 'Quotes', 'columns': ['Firm', 'Price'], 'rows': [['Oak', '$3,200'], ['Fern', '$3,850']],
                 'rests': [[old], [home]], 'sources': [old, home], 'used': [old, home]}
        with self.store.connect() as db:
            note_pages.ensure(db)
            db.execute("INSERT INTO note_pages(kind,title,area,by,data,created_at,updated_at) VALUES('living','Garden','work','owner',?,?,?)",
                       (json.dumps({'blocks': [block], 'past': [{'blocks': [block]}]}), NOW, NOW))
        self.disconnect()
        self.ask()
        self.run_it()
        data = self.rows("SELECT data FROM note_pages WHERE kind='living'")[0][0]
        self.assertNotIn('3,200', data)
        self.assertEqual(json.loads(data)['blocks'][0]['rows'], [['Fern', '$3,850']])

    def test_the_sweeps_by_message_read_no_whole_table(self):
        """These have a row per message or conversation: reading one whole holds every other writer up, however small the step."""
        with self.store.connect() as db:
            for module in (review_delivery, graph_history, inbox_state, inbox_areas):
                module.ensure(db)
            for table, column in (('review_given', 'event_id'), ('graph_history_events', 'event_id'), ('inbox_areas', 'event_id'),
                                  *(('inbox_state', c) for c in ('event_id', 'latest_id', 'ended_event'))):
                plan = ' '.join(r[3] for r in db.execute(f'EXPLAIN QUERY PLAN DELETE FROM {table} WHERE {column} IN (?,?)', (1, 2)))
                self.assertIn('USING', plan, (table, column))
                self.assertNotIn('SCAN', plan, (table, column))
            note_pages.ensure(db)
            asked = []
            db.set_trace_callback(asked.append)
            note_pages.messages_gone(db, [1, 2])
            db.set_trace_callback(None)
            for sql in [*(s for s in asked if 'event_id IN' in s), 'UPDATE note_page_lines SET event_id=NULL WHERE event_id IN (1,2)']:
                plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql))
                self.assertIn('note_page_lines_event', plan)


class Files(Data):
    """The folder of a to-do's Do it job, with what it downloaded."""
    def setUp(self):
        super().setUp()
        self.config['attachment_root'] = str(self.dir / 'attachments')
        self.path.write_text(json.dumps(self.config))
        for sid in ('gone', 'home'):
            (self.dir / 'attachments' / ('job-' + sid)).mkdir(parents=True)
            (self.dir / 'attachments' / ('job-' + sid) / 'contract.pdf').write_text('made up')
            with self.store.connect() as db:
                db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,?,?,'done',?,?)", (sid, 'd-' + sid, 'job-' + sid, NOW, NOW))

    def there(self):
        return sorted(p.name for p in (self.dir / 'attachments').iterdir())

    def stopped(self, after):
        """A run that ends after this step's commit, before anything else of it."""
        self.disconnect()
        self.ask()
        real = connection_data._step

        def step(store, stop, work):
            out = real(store, stop, work)
            if after(out[0]):
                raise connection_data.Stopped
            return out
        with mock.patch.object(connection_data, '_step', step), self.assertRaises(connection_data.Stopped):
            self.run_it()

    def test_a_stop_right_after_the_rows_went_still_takes_the_files_at_the_next_start(self):
        self.stopped(lambda out: isinstance(out, tuple) and 'job-gone' in out[1])
        self.assertEqual(self.rows("SELECT 1 FROM suggestions WHERE id='gone'"), [])
        self.assertEqual(self.there(), ['job-gone', 'job-home'])
        self.run_it()
        self.assertEqual(self.there(), ['job-home'])
        self.assertEqual(connections_left.items(self.config), [])

    def test_a_step_that_never_committed_keeps_its_files(self):
        """Noted, and then the power went: its rows are still there."""
        connection_data._files_left(self.store, self.config, {'rows': {}, 'jobs': ['job-gone'], 'todos': ['gone']})
        self.assertEqual(self.there(), ['job-gone', 'job-home'])


    def noted(self, *todos):
        for sid in todos:
            app = types.SimpleNamespace(store=self.store, _press_dir=lambda: self.dir / 'presses')
            presses.PressesApp._note_press(app, presses.Press({'suggestion_id': sid, 'choice': 'complete'}, None))

    def left(self):
        return sorted(json.loads(self.store.sealer.open_bytes(p.read_bytes()) if self.store.sealer else p.read_bytes())['args']['suggestion_id']
                      for p in (self.dir / 'presses').iterdir())

    def test_a_press_on_another_todo_is_still_carried_out(self):
        for sealer in (None, message_seal.Sealer(os.urandom(32))):
            with self.subTest(sealed=bool(sealer)):
                self.doCleanups()
                self.setUp()
                self.noted('gone', 'home', 'mixed')
                if sealer:
                    shutil.rmtree(self.dir / 'presses')
                    with mock.patch.object(self.store, 'sealer', sealer):
                        self.noted('gone', 'home')
                        presses.forget(self.dir / 'presses', sealer, {'gone'})
                        self.assertEqual(self.left(), ['home'])
                    continue
                self.disconnect()
                self.ask()
                self.run_it()
                self.assertEqual(self.left(), ['home', 'mixed'])

    def test_the_copy_of_one_that_waits_is_not_too_old(self):
        """The Machine was off for a week before it was made: the next start still writes in it, and a done one's goes."""
        self.disconnect()
        item = self.ask()
        folder, done = self.dir / 'work-removal-backups' / item['copy'], self.dir / 'work-removal-backups' / 'done'
        done.mkdir()
        for path in (folder, done):
            os.utime(path, (1, 1))
        self.assertEqual(work_removal.prune(self.config), 1)
        self.run_it()
        self.assertTrue((folder / 'events.sqlite').is_file())
        self.assertFalse(done.exists())


class Halfway(Data):
    def test_a_stop_at_any_step_leaves_whole_records_and_the_next_start_goes_on(self):
        class Stop:
            def __init__(self, after):
                self.after = after

            def wait(self, seconds):
                self.after -= 1
                return self.after < 0
        with mock.patch.object(connection_data, 'FIRST', 2), mock.patch.object(connection_data, 'MOST', 2):
            for after in (0, 1, 2, 4, 6, 8, 99):
                with self.subTest(after=after):
                    self.doCleanups()
                    self.setUp()
                    self.disconnect()
                    self.ask()
                    try:
                        self.run_it(Stop(after))
                        stopped = False
                    except connection_data.Stopped:
                        stopped = True
                        left = {r[0] for r in self.rows('SELECT id FROM events')}
                        for card, events in self.rows('SELECT id,event_ids FROM suggestions'):
                            self.assertLessEqual(set(json.loads(events)), left, card)  # never a to-do that points at a message that went
                        for table in ('decisions', 'facts'):
                            self.assertEqual(self.rows(f'SELECT id FROM {table} WHERE suggestion_id NOT IN (SELECT id FROM suggestions)'), [])
                        self.assertEqual([i['state'] for i in connections_left.items(self.config)], ['deleting'])
                        copy = connections_left.items(self.config)[0]['copy']
                        self.config = json.loads(self.path.read_text())  # as the next start reads it
                        self.run_it()
                        with machine_main.Store(self.dir / 'work-removal-backups' / copy / 'events.sqlite').connect() as db:
                            self.assertEqual(db.execute('SELECT count(*) FROM events').fetchone()[0], 11)  # the copy is the one from before
                    self.assertGone()
            self.assertFalse(stopped)  # the last of them ran to its end

    def test_a_note_goes_only_while_none_of_its_accounts_is_connected(self):
        """The running service may still read it (it takes a restart), however long that is; connected again, all stays."""
        with self.assertRaises(StopIteration):
            self.ask()  # still connected: nothing to ask for
        self.assertIsNone(connection_data.ask(self.path, self.config, [OLD], {}))
        self.assertEqual(connections_left.items(self.config), [])
        running = json.loads(json.dumps(self.config))
        self.disconnect()
        item = self.ask()
        saved = json.loads(self.path.read_text())
        self.assertEqual([connection_data.ready(c, saved, item) for c in (running, self.config)], ['wait', 'go'])
        self.assertEqual([connection_data.ready(c, running, item) for c in (running, self.config)], ['over', 'over'])

    def test_the_same_account_connected_meanwhile_gets_another_id_and_keeps_what_it_reads(self):
        self.disconnect()
        self.ask()
        real = connection_data.delete

        def delete(*args, **more):
            config = onboarding.load(self.path)
            again = {**OLD, 'new_id': True}
            config['accounts'].append(again)
            left_accounts.settle(config, again)
            onboarding.save(self.path, config)
            self.again = again['id']
            self.store.commit_page(self.again, {'cursor': 'n'}, [mail(self.again, 1)])
            return real(*args, **more)
        with mock.patch.object(connection_data, 'delete', delete):
            self.run_it()
        self.assertNotEqual(self.again, 'old-mail')
        self.assertEqual(self.rows('SELECT count(*) FROM events WHERE account_id=?', self.again), [(1,)])
        self.assertIn(self.again, [a['id'] for a in json.loads(self.path.read_text())['accounts']])


class Restored(Data):
    def journal(self):
        with self.store.connect() as db:
            return nightly_backup.journal(db, timeutil.clock(), self.config)

    def test_a_restore_of_a_snapshot_from_before_takes_it_out_again(self):
        """Also with the same account connected again since: what it read after that stays."""
        nightly_backup.folder(self.dir / 'events.sqlite').mkdir(parents=True)
        self.disconnect()
        self.ask()
        self.run_it()
        self.config['accounts'].append(OLD)  # connected again
        with mock.patch.object(nightly_backup, '_journal_key', lambda *a: b'k' * 32):
            found = json.loads(json.dumps(self.journal()))
            self.assertEqual(list(nightly_backup._gone_by(found['lists'], b'k' * 32)), ['old-mail'])
            self.assertNotIn('old-mail', json.dumps(found))
            lists, key = nightly_backup._lists(found, self.config)
            self.doCleanups()
            self.setUp()  # the snapshot from before
            with self.store.connect() as db:
                db.execute("UPDATE events SET ingested_at='2026-12-01T00:00:00+00:00'")
            self.store.commit_page('old-mail', {'cursor': 'n'}, [mail('old-mail', 9)])
            gone = message_seal.Sealer(key).seal(json.dumps([['old-mail', '2026-12-02T00:00:00+00:00']]))
            self.assertEqual(nightly_backup._data_gone(self.store, self.config, {**lists, 'gone': base64.b64encode(gone).decode()}, key, self.config), 1)
        self.assertEqual(sorted(r[0] for r in self.rows("SELECT source_id FROM events WHERE account_id='old-mail'")), ['old-mail-9', 'old-mail-typed'])


    def test_a_restore_takes_the_chats_too_and_its_own_journal_still_says_it(self):
        """A later restore, of a snapshot from before, with the journal this Machine made since."""
        at = '2099-01-01T00:00:00+00:00'
        nightly_backup.note_data_gone(self.dir / 'events.sqlite', {'tg': at, 'never-here': at}, make=True)
        with mock.patch.object(nightly_backup, '_journal_key', lambda *a: b'k' * 32):
            lists = json.loads(json.dumps(self.journal()))['lists']
        for lists_key in (b'k' * 32, b'n' * 32):  # the second time from the journal of the restored one, made with its own key
            self.doCleanups()
            self.setUp()
            folder = self.dir / 'telegram'
            folder.mkdir()
            (folder / telegram_store.DB_NAME).write_text('its chats')
            snapshot = {**self.config, 'accounts': [*self.config['accounts'], {'id': 'tg', 'service': 'telegram', 'store': str(folder)}]}
            self.assertFalse(nightly_backup.folder(self.dir / 'events.sqlite').exists())
            nightly_backup._data_gone(self.store, self.config, lists, lists_key, snapshot)
            self.assertFalse(folder.exists())
            with mock.patch.object(nightly_backup, '_journal_key', lambda *a: b'n' * 32):
                lists = json.loads(json.dumps(self.journal()))['lists']
            self.assertEqual(nightly_backup._gone_by(lists, b'n' * 32), {'tg': at, 'never-here': at})

    def test_a_restore_leaves_a_mirror_that_is_connected_or_read_on_alone(self):
        chats = {'id': 'tg', 'service': 'telegram', 'store': str(self.dir / 'telegram')}
        Path(chats['store']).mkdir()
        (Path(chats['store']) / telegram_store.DB_NAME).write_text('its chats')
        gone = base64.b64encode(message_seal.Sealer(b'k' * 32).seal(json.dumps([['tg', '2026-12-02T00:00:00+00:00']]))).decode()
        config = {**self.config, 'accounts': [*self.config['accounts'], chats]}
        nightly_backup._data_gone(self.store, config, {'gone': gone}, b'k' * 32, config)  # connected again
        self.store.commit_page('tg', {'cursor': 't'}, [mail('tg', 1, kind='telegram.message')])
        nightly_backup._data_gone(self.store, self.config, {'gone': gone}, b'k' * 32, config)  # and disconnected again, with its data kept
        self.assertTrue(Path(chats['store']).is_dir())

    def test_a_restore_leaves_other_connections_runs_alone(self):
        """The connection is not in the journal's settings any more and neither are its messages: that is this deletion, not a Work Fleet left."""
        nightly_backup.folder(self.dir / 'events.sqlite').mkdir(parents=True)
        self.disconnect()
        with self.store.connect() as db:
            db.execute("DELETE FROM facts WHERE suggestion_id LIKE 'typed%'")
            work_removal.drop_cards(db, {'typed', 'typed-and-mail'})
            db.execute("DELETE FROM events WHERE kind='owner.card'")
        self.ask()
        self.run_it()
        with mock.patch.object(nightly_backup, '_journal_key', lambda *a: b'k' * 32):
            lists, key = nightly_backup._lists(json.loads(json.dumps(self.journal())), self.config)
            for later in (False, True):  # it read on under the same id after that, and then left with its Work Fleet
                with self.subTest(later=later):
                    self.doCleanups()
                    self.setUp()  # the snapshot from before
                    with self.store.connect() as db:
                        db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence) VALUES('r9','ok',?,?,'what it read at home')", (NOW, NOW))
                        db.execute("UPDATE events SET ingested_at='2026-12-01T00:00:00+00:00'")
                        db.execute("UPDATE events SET ingested_at='2099-01-01T00:00:00+00:00' WHERE source_id='old-mail-7' AND ?", (later,))
                    with mock.patch('machine.work_removal.replay') as fleet:
                        self.assertEqual(nightly_backup._departed(self.store, self.path, self.config, lists, key), 1)
                    self.assertEqual(fleet.called, later)
                    self.assertEqual(nightly_backup._data_gone(self.store, self.config, lists, key, self.config), 1)
                    self.assertEqual(self.rows('SELECT evidence FROM profile_runs'), [('what it read at home',)])
                    self.assertEqual(self.rows("SELECT source_id FROM events WHERE account_id='old-mail' AND kind!='owner.card'"), [('old-mail-7',)] if later else [])


class Chats(Data):
    def store_of(self, name, *files):
        folder = self.dir / name
        folder.mkdir()
        for file in files:
            (folder / file).write_text('x')
        return str(folder)

    def forget(self, account):
        return connection_data.forget_chats(self.config, [account])

    def test_only_its_own_store_goes(self):
        one, two = self.store_of('wacli', 'wacli.db'), self.store_of('wacli-2', 'wacli.db')
        shutil.copytree(one, one + '.before-1.2')
        with mock.patch('machine.setup.whatsapp_setup.store_units', return_value=[]):
            self.assertEqual(self.forget({'id': 'wa', 'service': 'whatsapp', 'store': one}), 1)
            self.assertEqual(sorted(p.name for p in self.dir.glob('wacli*')), ['wacli-2'])
            self.config['accounts'].append({'id': 'wa2', 'service': 'whatsapp', 'store': two})
            self.assertEqual(self.forget({'id': 'wa', 'service': 'whatsapp', 'store': two}), 0)  # another connection reads it
        self.assertTrue(Path(two).is_dir())

    def test_a_folder_that_is_no_chat_store_or_one_the_owner_syncs_themselves_stays(self):
        other, own = self.store_of('documents', 'letter.txt'), self.store_of('mine', 'wacli.db')
        self.assertEqual(self.forget({'id': 'wa', 'service': 'whatsapp', 'store': other}), 0)
        with mock.patch('machine.setup.whatsapp_setup.store_units', return_value=['my-own-mirror.service']):
            self.assertEqual(self.forget({'id': 'wa', 'service': 'whatsapp', 'store': own}), 0)
        self.assertTrue(Path(other).is_dir() and Path(own).is_dir())

    def test_a_disconnect_notes_where_its_store_is(self):
        config = {'accounts': [{'id': 'wa', 'service': 'whatsapp', 'store': '/x/wacli', 'credential': 'secret'}]}
        after = {'accounts': []}
        left_accounts.saving(json.dumps(config), after, 'owner')
        note = after['left_accounts']['wa']
        self.assertEqual((note['store'], 'credential' in note, bool(note['at'])), ('/x/wacli', False, True))


class Press(Data):
    def setUp(self):
        super().setUp()
        self.pages = []
        self.app = types.SimpleNamespace(config=self.config, config_path=self.path, store=self.store, stop=threading.Event(), graph_later=lambda: None,
                                         connect_action=self.connect_action)
        for name in ('connection_data_action', 'connection_data_accounts', 'connection_data_start', 'connection_data_worker'):
            setattr(self.app, name, types.MethodType(getattr(ConnectionDataApp, name), self.app))
        self.addCleanup(self.app.stop.set)

    def connect_action(self, name, args, account_page=False):
        self.assertEqual((name, args), ('connect_remove', {'account': 'old-mail'}))
        self.assertEqual(connections_left.items(self.config), [])  # nothing is noted before it is done
        self.pages.append(account_page)
        self.disconnect()
        self.app.config = self.config
        return {'removed': 'old-mail', 'live': True, 'restarting': False}

    def press(self, name='connection_delete_data', **args):
        return self.app.connection_data_action(name, {'account': 'old-mail', **args}, owner_dashboard=True)

    def test_only_the_owner_from_the_dashboard(self):
        for name in ConnectionDataApp.ACTIONS:
            with self.assertRaises(OwnerError):
                self.app.connection_data_action(name, {'account': 'old-mail'})
            self.assertIn(name, actions.OWNER_ACTIONS)
            self.assertIn(name, actions.DASHBOARD_ACTIONS)

    def test_disconnect_and_delete(self):
        self.assertEqual(self.press('connection_data')['messages'], 7)
        self.assertEqual(self.press(), {'removed': 'old-mail', 'live': True, 'restarting': False, 'state': 'deleting'})
        self.app.connection_data_thread.join(30)
        self.assertGone()
        with self.assertRaises(OwnerError):
            self.press()

    def test_a_disconnect_that_fails_deletes_nothing(self):
        self.app.connect_action = mock.Mock(side_effect=OwnerError('A source is being set up; finish or stop that first'))
        with self.assertRaises(OwnerError):
            self.press()
        self.assertEqual(connections_left.items(self.config), [])
        self.assertEqual(self.rows("SELECT count(*) FROM events WHERE account_id='old-mail'"), [(8,)])

    def work(self):
        """The worker's one look, as at a service's start."""
        self.app.config = self.config = json.loads(self.path.read_text())
        self.app.stop = types.SimpleNamespace(set=lambda: None, wait=lambda seconds: seconds >= LOOK)  # until its next look
        self.app.connection_data_lock = threading.Lock()
        self.app.connection_data_worker()

    def assertStays(self):
        """Nothing is noted, a worker's look takes nothing, and neither does a plain disconnect after it."""
        self.assertEqual(connections_left.items(self.config), [])
        self.work()
        if any(a['id'] == 'old-mail' for a in self.config['accounts']):
            self.disconnect()
            self.work()
        self.assertEqual(self.rows("SELECT count(*) FROM events WHERE account_id='old-mail'"), [(8,)])
        self.assertEqual(self.rows('SELECT count(*) FROM suggestions'), [(5,)])

    def test_the_account_page_says_no_and_a_plain_disconnect_later_keeps_everything(self):
        """The page asks it first and never comes here; the same for a page closed before the answer, or a restart then."""
        self.press('connection_data')
        self.assertStays()

    def test_the_account_page_said_yes_and_the_page_was_closed(self):
        self.disconnect()  # the control plane's own removal, which looks the same as Remove on the setup page
        self.assertStays()
        with self.store.connect() as db:
            self.assertEqual([r.get('account') for r in connections_left.rows(db, self.config, [])], ['old-mail'])  # Delete data is there

    def test_the_account_page_said_yes_and_this_press_disconnects_it_here(self):
        self.assertEqual(self.press(hosted=True)['state'], 'deleting')
        self.assertEqual(self.pages, [True])
        self.app.connection_data_thread.join(30)
        self.assertGone()

    def test_the_control_planes_own_removal_came_first(self):
        self.disconnect()
        self.app.config = self.config
        self.press(hosted=True)
        self.assertEqual(self.pages, [])
        self.app.connection_data_thread.join(30)
        self.assertGone()

    def test_a_service_stopped_between_the_disconnect_and_the_note_keeps_everything(self):
        with mock.patch.object(connection_data, 'ask', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.press()
        self.assertStays()

    def test_connected_again_before_the_note_keeps_everything(self):
        real = self.app.connect_action

        def again(*args, **more):
            out = real(*args, **more)
            self.path.write_text(json.dumps({**json.loads(self.path.read_text()), 'accounts': [OLD, HOME]}))
            return out
        self.app.connect_action = again
        with self.assertRaises(OwnerError):
            self.press()
        self.assertStays()

    def test_connected_again_while_it_waits_for_a_restart(self):
        """Under another id: only what the press was about goes. Under the same one, by hand: it all stays, now and after
        the next plain disconnect."""
        self.app.connection_data_start = lambda: None
        self.press()
        saved = json.loads(self.path.read_text())
        new = {**OLD, 'new_id': True}
        saved['accounts'].append(new)
        left_accounts.settle(saved, new)
        self.assertNotEqual(new['id'], 'old-mail')
        self.assertEqual([i['state'] for i in connections_left.items(self.config)], ['waiting'])
        saved['accounts'][-1] = OLD
        self.path.write_text(json.dumps(saved))
        self.work()
        self.assertStays()

    def test_a_restart_carries_the_press_out(self):
        self.app.connection_data_start = lambda: None
        self.press()
        self.work()
        self.assertGone()

    def test_another_connection_with_the_same_address_keeps_its_own(self):
        """And disconnecting that one plainly takes nothing either."""
        twin = {**OLD, 'id': 'old-calendar', 'service': 'calendar'}
        self.config['accounts'].append(twin)
        self.path.write_text(json.dumps(self.config))
        self.store.commit_page('old-calendar', {'cursor': 'c'}, [mail('old-calendar', 1, kind='calendar.event')])
        self.press()
        self.app.connection_data_thread.join(30)
        onboarding.disconnect(self.path, 'old-calendar')
        self.work()
        self.assertEqual(self.rows("SELECT account_id,count(*) FROM events GROUP BY 1 ORDER BY 1"), [('home-mail', 3), ('old-calendar', 1), ('old-mail', 1)])

    def test_a_sign_in_that_ended_by_itself_takes_nothing(self):
        """Its grant is gone, the connection stays: no note, and Disconnect after it is the plain one."""
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET error='google_signin_expired' WHERE account_id='old-mail'")
        self.assertStays()

    def test_the_real_disconnect_takes_one_of_the_account_page_only_for_this_press(self):
        """connect_remove refuses a sign-in the account page holds, whatever a request says; only this press passes."""
        app = machine_main.App.__new__(machine_main.App)
        app.config, app.config_path, app.store = {**self.config, 'manage_url': 'https://account.example/setup'}, self.path, self.store
        with mock.patch('machine.app.connect.reconnect_help', side_effect=lambda a, manage: {'account_page': manage} if manage else {}), \
                mock.patch.object(app, 'retire_accounts', return_value=True), mock.patch.object(app, 'forget_device_grant'):
            with self.assertRaisesRegex(OwnerError, 'account page'):
                app.connect_action('connect_remove', {'account': 'old-mail', 'hosted': True, 'account_page': True})
            self.assertEqual(app.connect_action('connect_remove', {'account': 'old-mail'}, account_page=True)['removed'], 'old-mail')

    def test_its_google_docs_stop_with_it_and_keep_their_data(self):
        """They read with Gmail's sign-in, so they stop too; what they brought in is asked for apart, on their own row."""
        docs = {'id': 'old-docs', 'service': 'docs', 'provider': 'google', 'email': 'sam@old.example', 'boundary': 'work:Old', 'transport': 'gog', 'client': 'own'}
        self.config['accounts'] = [{**OLD, 'client': 'own'}, HOME, docs]
        self.path.write_text(json.dumps(self.config))
        self.assertEqual([a['id'] for a in gog_docs.with_mail(self.config, self.config['accounts'][0])], ['old-docs'])
        self.store.commit_page('old-docs', {'cursor': 'd'}, [mail('old-docs', 1, kind='docs.page')])
        self.assertEqual(self.press('connection_data')['messages'], 7)
        self.press()
        self.app.connection_data_thread.join(30)
        self.assertEqual([a['id'] for a in json.loads(self.path.read_text())['accounts']], ['home-mail'])
        self.assertEqual(self.rows("SELECT account_id,count(*) FROM events WHERE account_id LIKE 'old%' GROUP BY 1"), [('old-docs', 1), ('old-mail', 1)])
        with self.store.connect() as db:
            self.assertEqual([r['account'] for r in connections_left.rows(db, self.config, [])], ['old-docs'])

    def test_no_room_for_the_copy_changes_nothing(self):
        """Not even the disconnect."""
        with mock.patch.object(shutil, 'disk_usage', return_value=types.SimpleNamespace(free=1000)), self.assertRaises(OwnerError):
            self.press()
        self.assertIn('old-mail', [a['id'] for a in json.loads(self.path.read_text())['accounts']])
        self.assertStays()

    def test_one_shared_with_a_team_is_not_taken(self):
        for said in ({'shared_by': 'Kim'}, {'shared_with': 'Acme'}):
            with mock.patch('machine.app.connection_data.reconnect_help', return_value=said), self.assertRaises(OwnerError):
                self.press()

    def test_its_row_says_what_can_go_and_that_it_is_going(self):
        self.disconnect()
        receipts = [{'provider': 'google', 'email': 'sam@old.example', 'at': NOW, 'state': 'removed'},
                    {'provider': 'microsoft', 'email': 'sam@other.example', 'at': '2026-12-19T10:00:00+00:00', 'state': 'pending'}]
        with self.store.connect() as db:
            rows = connections_left.rows(db, self.config, receipts)
        self.assertEqual([(r['card_title'], r.get('account'), r['state']) for r in rows],
                         [('sam@old.example', 'old-mail', 'removed'), ('sam@other.example', None, 'pending')])  # one row, not two
        item = self.ask()
        connection_data.change(self.config, item['id'], state='deleting', done=3, total=8)
        with self.store.connect() as db:
            rows = connections_left.rows(db, self.config, [])
        self.assertEqual([(r['card_title'], r.get('account'), r['state'], r['done'], r['total']) for r in rows], [('sam@old.example', None, 'deleting', 3, 8)])
        self.assertEqual(names.disconnected_rows([]), [])


if __name__ == '__main__':
    unittest.main()
