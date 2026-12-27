"""Connected AIs see each to-do where the dashboard's lists have it (docs/ai-connections.md, Status): its status is
machine/cards.todo_state, the rule of dashboard/todos-for-you.js, and one that looks done (machine/cards.looks_done) is
in Done / dismissed, never with the open ones: not in list_todos' open, get_graph_record, list_events' due to-dos, the
brief or the to-do events. The CLI's `assistant tasks` places them the same way."""
import datetime as dt
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

from machine.ai import events as ai_events
from machine.learning import ai_learnings
from machine import notify
import timeutil
from machine.cards import looks_done, todo_state
from pinned import pinned
from test_ai_access import WORK_PERSON, Base, a

spec = importlib.util.spec_from_file_location('todo_states_cli', Path(__file__).parent.parent.joinpath('cli.py'))
cli = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cli)

# a later message says it's handled (machine/store/outcomes.py writes it so)
HINT = json.dumps({'reason': 'A later message says it was handled', 'event_ids': [1], 'at': '2026-11-30T08:00:00+00:00'})
# key: (stored status, its run's outcome state, handled_hint, preparation status, the dashboard's state)
CASES = {
    'ready': ('prepared', None, None, None, 'prepared'),
    'asks': ('pending', None, None, None, 'needs you'),
    'needs': ('prepared', {'state': 'needs_you', 'needs': 'Which day works?'}, None, None, 'needs you'),  # nothing ready, only a question
    'stuck': ('accepted', None, None, 'blocked', 'needs you'),
    'working': ('accepted', None, None, 'running', 'preparing'),
    'changes': ('instructions', None, None, None, 'preparing'),
    'waiting': ('prepared', 'waiting', None, None, 'waiting on others'),
    'found_done': ('prepared', 'already_done', None, None, 'looks done'),  # its run found it done already
    'handled': ('pending', None, HINT, None, 'looks done'),
    'handled_ready': ('prepared', None, HINT, None, 'looks done'),
    'sleeping': ('snoozed', 'already_done', HINT, None, 'snoozed'),  # Later wins: it sits under Coming back later
    'done': ('completed', None, None, None, 'done'),
    'dismissed': ('rejected', None, None, None, 'dismissed'),
}
OPEN_LIST = {'ready', 'asks', 'needs', 'stuck', 'working', 'changes', 'waiting'}
LOOKS_DONE = {'found_done', 'handled', 'handled_ready'}
MINE = 'SELECT * FROM suggestions WHERE id IN (SELECT value FROM json_each(?))'


class TodoStates(Base):
    def setUp(self):
        super().setUp()
        self.ids = {}
        stamp = a.now()
        with self.db() as db:
            db.execute("UPDATE suggestions SET status='rejected'")  # Base's own two: dismissed, out of every list here
        for n, (key, (status, state, hint, run, _)) in enumerate(CASES.items()):
            self.ids[key] = self.store.suggest('w:' + key, 'To-do ' + key, 'Why ' + key, [1], when='now', work=True)['id']
            with self.db() as db:  # newest first in CASES' order
                db.execute('UPDATE suggestions SET status=?,outcome=?,handled_hint=?,deliver_after=NULL,created_at=? WHERE id=?',
                           (status, json.dumps(state if isinstance(state, dict) else {'state': state}) if state else None, hint,
                            (dt.datetime.fromisoformat(stamp) - dt.timedelta(minutes=n)).isoformat(), self.ids[key]))
                if run:
                    db.execute('INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?)',
                               (self.ids[key], 'd-' + key, 'j-' + key, run, stamp, stamp))
        self.key = {v: k for k, v in self.ids.items()}
        _, tokens = self.signed_in()
        self.bearer = tokens['access_token']

    def listed(self, **args):
        error, out = self.tool(self.bearer, 'list_todos', limit=50, **args)
        self.assertFalse(error, out)
        return [(self.key[t['id']], t['status']) for t in out['todos']]

    def test_each_status_is_the_dashboards_word(self):
        found = dict(self.listed() + self.listed(status='snoozed') + self.listed(status='done'))
        want = {k: c[4] for k, c in CASES.items() if k != 'dismissed'}
        self.assertEqual(found, want)
        for key in want:  # get_todo says the same, also for one that looks done
            error, item = self.tool(self.bearer, 'get_todo', id=self.ids[key])
            self.assertEqual((error, item['status']), (False, want[key]), key)
        self.assertTrue(self.tool(self.bearer, 'get_todo', id=self.ids['dismissed'])[0])  # as before: not here

    def test_provider_wait_is_the_same_on_list_and_detail(self):
        sid = self.ids['working']
        with self.db() as db:
            db.execute("UPDATE preparations SET status='queued',error='provider_overloaded',provider_wait=? WHERE suggestion_id=?",
                       (json.dumps({'name': 'OpenAI'}), sid))
        error, item = self.tool(self.bearer, 'get_todo', id=sid)
        self.assertFalse(error, item)
        error, out = self.tool(self.bearer, 'list_todos', limit=50)
        self.assertFalse(error, out)
        row = next(r for r in out['todos'] if r['id'] == sid)
        self.assertEqual(item['status'], 'preparing')
        self.assertEqual(row['status_note'], item['status_note'])
        self.assertEqual(row['status_note'], 'OpenAI is overloaded right now. I’ll carry on as soon as it answers.')

    def test_open_is_the_open_lists_and_done_is_newest_first(self):
        self.assertEqual({k for k, _ in self.listed()}, OPEN_LIST)
        self.assertEqual([k for k, _ in self.listed(status='snoozed')], ['sleeping'])
        # by when each was done or started to look done: the two handled on the same day in November come last
        handled = sorted(('handled', 'handled_ready'), key=self.ids.get, reverse=True)
        self.assertEqual([k for k, _ in self.listed(status='done')], ['found_done', 'done', *handled])

    def test_priority_matches_dashboard_cards_before_paging_and_respects_area(self):
        with pinned('2026-12-16T12:00:00Z'):
            key = self.signed_in(area='work')[1]['access_token']
            open_ids = [self.ids[k] for k in OPEN_LIST]
            with self.db() as db:
                db.execute('UPDATE suggestions SET created_at=? WHERE id IN (SELECT value FROM json_each(?))',
                           ('2026-12-16T08:00:00+00:00', json.dumps(open_ids)))
                db.execute('UPDATE suggestions SET due=? WHERE id=?', ('2026-12-17', self.ids['ready']))
                db.execute("UPDATE suggestions SET importance='high' WHERE id=?", (self.ids['stuck'],))
                db.execute('UPDATE suggestions SET title=?, created_at=?, due=? WHERE id=?',
                           ('File the 911 call report', '2026-11-24T08:00:00+00:00', '2026-12-16', self.ids['waiting']))
                db.execute("UPDATE suggestions SET status='pending', urgent=1 WHERE id=?", (self.home_card,))
                db.execute('UPDATE suggestions SET urgent=1, created_at=? WHERE id=?',
                           ('2026-12-14T08:00:00+00:00', self.ids['changes']))
                db.execute('UPDATE suggestions SET urgent=1, created_at=? WHERE id=?',
                           ('2026-12-15T08:00:00+00:00', self.ids['asks']))
                rows = [dict(r) for r in db.execute(MINE, (json.dumps(open_ids),))]
                self.store.card_views(db, rows, jobs=False)
                dashboard = [r['id'] for r in notify.open_order(rows, timeutil.clock(timeutil.local_tz()))]
            self.assertEqual([sid for sid in dashboard if sid != self.ids['waiting']][:2], [self.ids[k] for k in ('ready', 'stuck')])
            urgent = {self.ids[k] for k in ('asks', 'changes')}
            waiting = self.ids['waiting']  # For you in the dashboard's order, then Waiting on others, whatever its priority
            self.assertNotEqual(dashboard[-1], waiting)
            order = [sid for sid in dashboard if sid != waiting] + [waiting]
            for offset in (0, 5):
                error, out = self.tool(key, 'list_todos', limit=5, offset=offset)
                self.assertFalse(error, out)
                self.assertEqual(out['total'], len(order))
                self.assertEqual([x['id'] for x in out['todos']], order[offset:offset + 5])
                self.assertEqual({x['id'] for x in out['todos'] if x.get('urgent')}, urgent & set(order[offset:offset + 5]))

    def test_one_rule_with_the_dashboard_on_stored_rows(self):
        with self.db() as db:
            rows = {r['id']: dict(r) for r in db.execute(MINE, (json.dumps(list(self.ids.values())),))}
            states = self.app.ai_states(db, rows.values())
            for sid, row in rows.items():
                key = self.key[sid]
                self.assertEqual(states[sid], CASES[key][4], key)
                self.assertEqual(looks_done(row), key in LOOKS_DONE, key)
                if CASES[key][3] is None:  # without a run, todo_state on the bare row says the same
                    self.assertEqual(states[sid], todo_state(row, db), key)

    def test_a_record_and_the_due_days_leave_out_the_ones_that_look_done(self):
        today = dt.date.today().isoformat()
        with self.db() as db:
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                       (WORK_PERSON, 'person', 'Sam Client', 1.0, a.now(), 3, json.dumps({'side': 'work', 'identifiers': [WORK_PERSON]})))
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (WORK_PERSON, 1, a.now()))
            db.execute('UPDATE suggestions SET due=?', (today,))
        error, out = self.tool(self.bearer, 'get_graph_record', id=WORK_PERSON)
        self.assertFalse(error, out)
        self.assertEqual({self.key[t['id']]: t['status'] for t in out['todos']}, {k: CASES[k][4] for k in OPEN_LIST | {'sleeping'}})
        out, _ = self.app.ai_tool_list_events({'area': 'both'}, {'day': today})
        self.assertEqual({self.key[t['id']]: t['status'] for t in out['due_todos']}, {k: CASES[k][4] for k in OPEN_LIST})

    def test_the_brief_and_the_events_leave_out_the_ones_that_look_done(self):
        connection = {'id': 'aic_x', 'area': 'both', 'name': 'Claude'}
        at = dt.datetime.fromisoformat(a.now())
        with self.db() as db:
            made = {self.key[todo] for *_, todo in ai_events.todos_created(self.app, db, connection, {}, at - dt.timedelta(hours=2), at)}
        self.assertEqual(made, OPEN_LIST)
        with patch.object(ai_learnings, 'brief_text', side_effect=lambda *args: args[5]):
            changes = self.app.ai_brief_text(connection)
        self.assertEqual(changes['todos'][0], len(OPEN_LIST))

    def test_the_cli_places_them_as_the_dashboard_does(self):
        with self.db() as db:
            tasks = {self.key[r['id']]: dict(r) for r in db.execute(MINE, (json.dumps(list(self.ids.values())),))}
        groups = {k: cli.group_of(t) for k, t in tasks.items()}
        self.assertEqual({k for k, g in groups.items() if g == 'outstanding'}, OPEN_LIST)
        self.assertEqual({k for k, g in groups.items() if g == 'done'}, LOOKS_DONE | {'done', 'dismissed'})
        self.assertEqual(groups['sleeping'], 'later')
        self.assertEqual((cli.state_label(tasks['found_done']), cli.state_label(tasks['waiting'])), ('Looks done', 'Waiting on others'))
