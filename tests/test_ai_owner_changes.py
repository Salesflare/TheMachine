"""A connected AI's changes on the owner's own lists (docs/ai-connections.md): Move between Work and Personal
(move_todo), Done or Not needed on a promise and its date (close_promise, move_promise_due), Pause and Resume on a
routine (pause_routine, resume_routine) and a project's description (update_record). Read & edit only, in the
connection's area, through the app's own paths with the AI as the source, and Undo in Activity."""
import datetime as dt
import json
from unittest.mock import patch

from machine.runs import activity_log
from machine import ai_access
from machine.graph import core as graph
from machine.routines import core as routines
from machine.store.promises import owner_dropped
from test_ai_access import Base

LATER = (dt.date.today() + dt.timedelta(days=30)).isoformat()
LATEST = (dt.date.today() + dt.timedelta(days=45)).isoformat()


class OwnerChanges(Base):
    def cid(self):
        with self.db() as db:
            return db.execute('SELECT id FROM ai_connections ORDER BY created_at DESC, rowid DESC LIMIT 1').fetchone()[0]

    def undo(self, nth=0):
        with self.db() as db:
            undo = [x['undo'] for x in activity_log.page(db, self.app.config, kind='ai')['items'] if 'undo' in x][nth]
        return self.app.action('ai_undo', {'id': undo['id']}, owner_dashboard=True)

    def promise(self, due=LATER, event=1):
        return self.store.promise({'direction': 'theirs', 'event_id': event, 'who': 'Sam', 'what': 'send the deck', 'due': due})['id']

    def promise_row(self, pid):
        with self.db() as db:
            return dict(db.execute('SELECT status,note,due FROM promises WHERE id=?', (pid,)).fetchone())

    def card_row(self, cid):
        with self.db() as db:
            return dict(db.execute('SELECT status,snoozed_until,area FROM suggestions WHERE id=?', (cid,)).fetchone())

    def card_it(self, pid, cid):
        with self.db() as db:
            db.execute("UPDATE promises SET status='carded',suggestion_id=? WHERE id=?", (cid, pid))

    def routine(self, name='Sum up my deals', work=True):
        now = self.app.routines_now()
        with self.db() as db:
            return routines.create(db, name, 'daily', now.date(), '08:00', now, self.app.routines_stamp(), work=work)

    def test_listed_with_the_right_hints(self):
        tools = {t['name']: t for t in ai_access.tool_list()}
        hints = {n: (tools[n]['annotations']['readOnlyHint'], tools[n]['annotations']['destructiveHint'], tools[n]['annotations']['idempotentHint'])
                 for n in ('move_todo', 'close_promise', 'move_promise_due', 'list_routines', 'pause_routine', 'resume_routine')}
        self.assertEqual(hints, {'move_todo': (False, True, True), 'close_promise': (False, True, True), 'move_promise_due': (False, True, True),
                                 'list_routines': (True, False, True), 'pause_routine': (False, False, True), 'resume_routine': (False, False, True)})
        self.assertNotIn('send', ' '.join(tools))

    def test_read_access_is_refused(self):
        _, tokens = self.signed_in('read')
        pid, rid = self.promise(), self.routine()
        for name, args in (('move_todo', {'id': self.work_card, 'area': 'personal'}), ('close_promise', {'id': pid, 'outcome': 'kept'}),
                           ('move_promise_due', {'id': pid, 'due': LATEST}), ('pause_routine', {'id': rid})):
            error, text = self.tool(tokens['access_token'], name, **args)
            self.assertTrue(error, name)
            self.assertIn('can only read', text)
        self.assertEqual(self.promise_row(pid)['status'], 'open')

    # ---- Move

    def test_move_is_the_apps_own_with_the_ais_name_and_undo_moves_it_back(self):
        self.store.accounts = self.app.config['accounts']
        _, tokens = self.signed_in('draft')
        error, out = self.tool(tokens['access_token'], 'move_todo', id=self.work_card, area='personal')
        self.assertFalse(error, out)
        with self.db() as db:
            row = db.execute('SELECT area FROM suggestions WHERE id=?', (self.work_card,)).fetchone()
            last = db.execute('SELECT choice,source FROM decisions WHERE suggestion_id=? ORDER BY rowid DESC LIMIT 1', (self.work_card,)).fetchone()
        self.assertEqual((row['area'], tuple(last)), ('personal', ('move', 'ai:' + self.cid())))
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            said = [i['text'] for i in self.app.card_chat(self.work_card, None)['items'] if i['kind'] == 'event']
        self.assertIn('Moved to Personal in Claude', said)
        self.assertEqual(self.undo(), {'undone': True})
        with self.db() as db:
            self.assertNotEqual(db.execute('SELECT area FROM suggestions WHERE id=?', (self.work_card,)).fetchone()[0], 'personal')

    def test_move_needs_a_connection_that_sees_both_and_never_into_work_with_messages_on(self):
        _, tokens = self.signed_in('draft', area='work')
        self.assertEqual(self.tool(tokens['access_token'], 'move_todo', id=self.work_card, area='personal'),
                         (True, 'This connection sees only Work or only Personal, so it cannot move to-dos between them'))
        _, tokens = self.signed_in('draft')
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1 WHERE id=?', (self.cid(),))
        error, text = self.tool(tokens['access_token'], 'move_todo', id=self.home_card, area='work')
        self.assertTrue(error)
        self.assertIn('Messages is on', text)

    # ---- Promises

    def test_close_promise_is_the_owners_done_with_the_ais_note_and_undo_opens_it_again(self):
        _, tokens = self.signed_in('draft')
        pid = self.promise()
        error, out = self.tool(tokens['access_token'], 'close_promise', id=pid, outcome='kept')
        self.assertFalse(error, out)
        self.assertEqual(self.promise_row(pid)['status'], 'kept')
        self.assertEqual(self.promise_row(pid)['note'], 'Done (Claude)')
        with self.db() as db:
            self.assertEqual(db.execute("SELECT detail FROM promise_log WHERE promise_id=? AND kind='kept'", (pid,)).fetchone()[0], 'ai:' + self.cid())
        self.assertEqual(self.undo(), {'undone': True})
        self.assertEqual((self.promise_row(pid)['status'], self.promise_row(pid)['note']), ('open', None))

    def test_undo_change_takes_back_its_own_close_or_date_on_a_promise(self):
        self.app.config.pop('ai_apps', None)  # on by default; undo_change is behind it
        _, tokens = self.signed_in('draft')
        _, other = self.signed_in('draft')
        pid = self.promise()
        self.assertFalse(self.tool(tokens['access_token'], 'close_promise', id=pid, outcome='dropped', note='They canceled')[0])
        error, text = self.tool(other['access_token'], 'undo_change', promise=pid)  # another AI's change is not its own
        self.assertTrue(error)
        self.assertIn('no change to that promise', text)
        error, out = self.tool(tokens['access_token'], 'undo_change', promise=pid)
        self.assertFalse(error, out)
        self.assertEqual((out['promise'], out['undone'], out['status']), (pid, True, 'open'))
        self.assertEqual((self.promise_row(pid)['status'], self.promise_row(pid)['note']), ('open', None))
        self.assertTrue(self.tool(tokens['access_token'], 'undo_change', promise=pid)[0])  # once only
        self.assertFalse(self.tool(tokens['access_token'], 'move_promise_due', id=pid, due=LATEST)[0])
        self.assertFalse(self.tool(tokens['access_token'], 'undo_change', promise=pid)[0])
        self.assertEqual(self.promise_row(pid)['due'], LATER)

    def test_an_ais_not_needed_is_never_the_owners_own(self):
        _, tokens = self.signed_in('draft')
        pid = self.promise()
        self.assertFalse(self.tool(tokens['access_token'], 'close_promise', id=pid, outcome='dropped', note='They canceled')[0])
        with self.db() as db:
            self.assertEqual(owner_dropped(db, 1, 'theirs'), [])
        self.assertEqual(self.promise_row(pid)['note'], 'They canceled')

    def test_a_promise_that_is_a_to_do_closes_on_its_to_do(self):
        _, tokens = self.signed_in('draft')
        pid = self.promise()
        self.card_it(pid, self.work_card)
        card = self.card_row(self.work_card)
        error, text = self.tool(tokens['access_token'], 'close_promise', id=pid, outcome='kept')
        self.assertTrue(error)
        self.assertIn('mark_done or dismiss_todo on to-do ' + self.work_card, text)
        error, text = self.tool(tokens['access_token'], 'move_promise_due', id=pid, due=LATEST)  # its to-do's own snooze_todo
        self.assertTrue(error)
        self.assertIn('snooze_todo on to-do ' + self.work_card, text)
        self.assertEqual(self.promise_row(pid)['due'], LATER)
        self.assertEqual(self.card_row(self.work_card), card)  # its to-do: never snoozed or closed from here

    def test_a_promise_that_became_a_to_do_after_the_check_is_never_changed(self):
        """Codex review: the linked to-do's area and snooze are never touched through a promise. Carded between the
        area check and the write, the write's own transaction refuses it."""
        _, tokens = self.signed_in('draft', area='personal')
        pid = self.promise(event=2)  # a Personal promise
        stale = [p for p in self.store.promises() if p['id'] == pid]
        self.card_it(pid, self.work_card)  # a Work to-do, outside this Personal connection
        card = self.card_row(self.work_card)
        with patch.object(self.store, 'promises', return_value=stale):
            for name, args in (('move_promise_due', {'due': LATEST}), ('close_promise', {'outcome': 'kept'})):
                error, text = self.tool(tokens['access_token'], name, id=pid, **args)
                self.assertTrue(error, name)
                self.assertIn('changed just now', text)
        self.assertEqual((self.promise_row(pid)['status'], self.promise_row(pid)['due']), ('carded', LATER))
        self.assertEqual(self.card_row(self.work_card), card)

    def test_undo_of_a_date_never_snoozes_the_to_do_it_became(self):
        """Codex review: Undo puts only a still-open promise's date back, so it never leaves or moves a to-do's snooze."""
        _, tokens = self.signed_in('draft')
        pid = self.promise()
        self.assertFalse(self.tool(tokens['access_token'], 'move_promise_due', id=pid, due=LATEST)[0])
        self.card_it(pid, self.work_card)
        card = self.card_row(self.work_card)
        with self.assertRaises(ValueError) as said:
            self.undo()
        self.assertIn('changed again', str(said.exception))
        self.assertEqual(self.card_row(self.work_card), card)
        self.assertEqual(self.promise_row(pid)['due'], LATEST)

    def test_move_promise_due_and_undo_puts_the_date_back(self):
        _, tokens = self.signed_in('draft')
        pid = self.promise()
        error, out = self.tool(tokens['access_token'], 'move_promise_due', id=pid, due=LATEST)
        self.assertFalse(error, out)
        self.assertEqual(self.promise_row(pid)['due'], LATEST)
        self.assertEqual(self.tool(tokens['access_token'], 'move_promise_due', id=pid, due=LATEST), (True, 'That is its date already'))
        self.assertEqual(self.undo(), {'undone': True})
        self.assertEqual(self.promise_row(pid)['due'], LATER)

    def test_undo_never_overwrites_a_newer_close(self):
        _, tokens = self.signed_in('draft')
        pid = self.promise()
        self.tool(tokens['access_token'], 'move_promise_due', id=pid, due=LATEST)
        self.app.action('promise_due', {'id': pid, 'due': LATER}, owner_dashboard=True)
        with self.assertRaises(ValueError) as said:
            self.undo()
        self.assertIn('changed again', str(said.exception))

    def test_the_dashboards_undo_reopens_a_promise_with_its_note(self):
        pid = self.promise()
        with self.db() as db:
            db.execute("UPDATE promises SET note='Asked twice' WHERE id=?", (pid,))
        closed = self.app.action('promise_close', {'id': pid, 'status': 'dropped'}, owner_dashboard=True)
        self.assertEqual(closed['note_before'], 'Asked twice')
        self.app.action('promise_reopen', {'id': pid, 'note': closed['note_before']}, owner_dashboard=True)
        self.assertEqual((self.promise_row(pid)['status'], self.promise_row(pid)['note']), ('open', 'Asked twice'))
        with self.assertRaises(ValueError):
            self.app.action('promise_reopen', {'id': pid}, owner_dashboard=True)

    # ---- Routines

    def test_list_pause_resume_and_undo(self):
        _, tokens = self.signed_in('draft')
        rid = self.routine()
        with self.db() as db:
            db.execute("UPDATE routines SET waiting='get_data' WHERE id=?", (rid,))
        error, out = self.tool(tokens['access_token'], 'list_routines')
        self.assertIn('Get data', out['routines'][0]['waiting'])
        self.assertIsNone(out['routines'][0]['next_due'])
        self.assertEqual([(r['id'], r['state']) for r in out['routines']], [(rid, 'on')])
        error, out = self.tool(tokens['access_token'], 'pause_routine', id=rid)
        self.assertFalse(error, out)
        self.assertEqual(self.tool(tokens['access_token'], 'pause_routine', id=rid), (True, 'It is paused already'))
        self.assertEqual(self.undo(), {'undone': True})
        with self.db() as db:
            self.assertEqual(db.execute('SELECT state FROM routines WHERE id=?', (rid,)).fetchone()[0], 'on')

    def test_routines_only_for_a_connection_that_sees_both_areas(self):
        """Codex review: a routine's work flag isn't its area (the owner's own are all saved as Personal), so a
        connection scoped to one side never sees or changes any, neither side's."""
        work, home = self.routine('Sum up my open deals', work=False), self.routine('Water the plants', work=True)
        for area in ('work', 'personal'):
            _, tokens = self.signed_in('draft', area=area)
            self.assertEqual(self.tool(tokens['access_token'], 'list_routines'), (True, self.app.ROUTINES_BOTH))
            for rid in (work, home):
                self.assertEqual(self.tool(tokens['access_token'], 'pause_routine', id=rid), (True, self.app.ROUTINES_BOTH))
        with self.db() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT state FROM routines')}, {'on'})

    # ---- a project's description

    def test_a_projects_description_with_undo(self):
        _, tokens = self.signed_in('draft')
        with self.db() as db:
            graph.ensure(db)
            db.execute("INSERT INTO projects(id,name,created_at) VALUES(7,'Acme rollout',?)", (ai_access.stamp(),))
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES('project:7','project','Acme rollout',1.0,?,3,'{}')",
                       (ai_access.stamp(),))
        error, out = self.tool(tokens['access_token'], 'update_record', id='project:7', details={'about': 'The alloy line rollout'})
        self.assertFalse(error, out)
        with self.db() as db:
            row = db.execute('SELECT about,about_by,about_sources FROM projects WHERE id=7').fetchone()
        self.assertEqual((row['about'], row['about_by'], json.loads(row['about_sources'])), ('The alloy line rollout', 'owner', ['ai:' + self.cid()]))
        self.assertEqual(self.undo(), {'undone': True})
        with self.db() as db:
            self.assertIsNone(db.execute('SELECT about FROM projects WHERE id=7').fetchone()[0])
