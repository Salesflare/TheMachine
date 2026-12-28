"""Grant history (machine/grant_history.py): every permission change is appended with who, when and from what to what; each
outbox step names the grants in force when it was approved; no credential or name gets in; Work Fleet removal reaches
it; and it stays a record: nothing reads it to decide, and a new writer of a covered setting that skips it fails here."""
import ast
import datetime as dt
import json
import re
import tempfile
import unittest
from pathlib import Path

from pinned import pinned
from test_assistant import event
import test_architecture as arch

from machine import ai_access
from machine.sources import enrichment
from machine.fleet import core as fleet
from machine.people import follow_ups
from machine import grant_history
import machine.main as machine_main
import onboarding
from machine import security_levels
from machine.learning import team_learnings
from machine import work_removal
from machine.app import card_chat

NOW = dt.datetime(2026, 11, 28, 9, 0, tzinfo=dt.timezone.utc)
SECRETS = ('s3cr3t-token-value', 'xoxb-made-up', 'Acme Rockets', '/keys/work-reply.json', '424242', 'sam@acme.example', 'Robin Example')
COLUMNS = 'id,at,kind,grantor,target_kind,target_id,setting,version,scope,change,was,now,until,basis,account_id'
WORK = {'id': 'work', 'service': 'gmail', 'email': 'sam@acme.example', 'boundary': 'work:Acme Rockets', 'boundary_by': 'owner',
        'reply_credential': '/keys/work-reply.json', 'token': 's3cr3t-token-value', 'exclude': ['Robin Example']}
HOME = {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal:Home'}


def rows(db, where='1=1', args=()):
    names = COLUMNS.split(',')
    return [dict(zip(names, r)) for r in db.execute(f'SELECT {COLUMNS} FROM grant_history WHERE {where} ORDER BY id', args).fetchall()]


def last(db, target_kind, target_id, setting):
    found = rows(db, 'target_kind=? AND target_id=? AND setting=?', (target_kind, str(target_id), setting))
    return found[-1] if found else None


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        pin = pinned(NOW)
        self.pin = pin.__enter__()
        self.addCleanup(pin.__exit__, None, None, None)
        self.path = Path(temp.name) / 'events.sqlite'
        self.config_path = Path(temp.name) / 'config.json'
        self.store = machine_main.Store(self.path)
        self.config = {'database': str(self.path), 'accounts': [dict(WORK), dict(HOME)], 'telegram_owner': '424242',
                       'credentials': {'fleet': '/keys/fleet.json', 'slack': 'xoxb-made-up'}}

    def card(self, n=1, account='work'):
        self.store.commit_page(account, {}, [event(account=account, source=f'm{n}')])
        sid = self.store.suggest(f'task-{n}', 'Reply about the offer', 'Body', [n])['id']
        draft = {'kind': 'email', 'revision': f'r{n}', 'label': 'Send', 'account_id': account, 'from': 'sam@acme.example',
                 'to': ['robin@globex.example'], 'subject': 'Pricing', 'body': 'Hello'}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(draft), sid))
        return sid, draft['revision']

    def job(self, sid):
        with self.store.connect() as db:
            return db.execute('SELECT id,status FROM action_jobs WHERE suggestion_id=?', (sid,)).fetchone()


class Captured(Base):
    def test_what_already_held_is_a_baseline_nobody_is_named_for(self):
        with self.store.connect() as db:
            level = last(db, 'machine', 'security', 'level')
        self.assertEqual((level['now'], level['change'], level['grantor'], level['basis'], level['version']), ('standard', 'added', 'unknown', 'baseline', 1))

    def test_a_connection_added_changed_and_removed(self):
        onboarding.save(self.config_path, self.config)
        with self.store.connect() as db:
            self.assertEqual({r['basis'] for r in rows(db, "target_kind='account'")}, {'onboarding.save'})
            self.assertEqual({r['grantor'] for r in rows(db, "target_kind='account'")}, {'owner'})
            side = last(db, 'account', 'work', 'side')
            self.assertEqual((side['now'], side['scope'], side['account_id']), ('work', 'work', 'work'))  # work, never the company's name
            self.assertEqual(last(db, 'account', 'work', 'replies')['now'], 'on')
            self.assertEqual(last(db, 'account', 'work', 'excluded')['now'], '1')
            self.assertEqual(last(db, 'machine', 'config', 'telegram_owner')['now'], 'set')
        self.pin.move(hours=1)
        self.config['accounts'][0]['actions'] = False
        card_chat.save_hours(self.config_path, {'accounts': self.config['accounts'], 'self_fix_auto': False})
        with self.store.connect() as db:
            actions = last(db, 'account', 'work', 'actions')
            self.assertEqual((actions['was'], actions['now'], actions['change'], actions['version'], actions['basis']), ('on', 'off', 'changed', 2, 'save_hours'))
            self.assertEqual((last(db, 'machine', 'config', 'self_fix_auto')['was'], last(db, 'machine', 'config', 'self_fix_auto')['now']), ('on', 'off'))
            count = len(rows(db))
        self.pin.move(hours=1)
        self.config['accounts'] = [dict(HOME)]
        onboarding.save(self.config_path, {**self.config, 'self_fix_auto': False}, by='admin')
        with self.store.connect() as db:
            gone = last(db, 'account', 'work', 'connected')
            self.assertEqual((gone['change'], gone['was'], gone['now'], gone['grantor'], gone['version']), ('removed', 'gmail', None, 'admin', 2))
            self.assertEqual(last(db, 'account', 'home', 'connected')['change'], 'added')  # untouched
            self.assertGreater(len(rows(db)), count)
            count = len(rows(db))
        onboarding.save(self.config_path, {**self.config, 'self_fix_auto': False, 'timezone': 'Europe/Brussels'})  # no permission in it
        with self.store.connect() as db:
            self.assertEqual(len(rows(db)), count)

    def test_a_hand_edit_is_found_at_the_next_start(self):
        self.assertGreater(grant_history.reconcile(self.store.connect, self.config), 0)
        with self.store.connect() as db:
            self.assertEqual((last(db, 'account', 'work', 'connected')['basis'], last(db, 'account', 'work', 'connected')['grantor']), ('baseline', 'unknown'))
        self.assertEqual(grant_history.reconcile(self.store.connect, self.config), 0)  # a replay adds nothing
        self.config['prepare_ahead'] = False
        self.assertEqual(grant_history.reconcile(self.store.connect, self.config), 1)
        with self.store.connect() as db:
            found = last(db, 'machine', 'config', 'prepare_ahead')
        self.assertEqual((found['was'], found['now'], found['basis'], found['grantor']), ('on', 'off', 'found', 'unknown'))

    def test_security_settings_and_the_level_they_add_up_to(self):
        with self.store.connect() as db:
            security_levels.set_pref(db, 'notify_text', 'off')
            text, level = last(db, 'machine', 'security', 'notify_text'), last(db, 'machine', 'security', 'level')
            self.assertEqual((text['was'], text['now'], text['grantor'], text['kind']), ('on', 'off', 'owner', 'security'))
            self.assertEqual((level['was'], level['now']), ('standard', 'custom'))
            enrichment.set_people(db, False)
            self.assertEqual(last(db, 'machine', 'security', 'people_lookup')['now'], 'off')

    def test_sharing_learnings_and_votes(self):
        with self.store.connect() as db:
            team_learnings.set_vote(db, 'off')
            self.assertEqual((last(db, 'machine', 'learnings', 'vote')['now'], last(db, 'machine', 'learnings', 'vote')['kind']), ('off', 'sharing'))
            team_learnings.set_auto(db, True)
            self.assertEqual((last(db, 'machine', 'learnings', 'auto')['now'], last(db, 'machine', 'learnings', 'auto')['kind']), ('on', 'standing'))
            team_learnings.set_offer(db, False)
            self.assertEqual(last(db, 'machine', 'learnings', 'auto')['now'], 'off')
            self.assertEqual(last(db, 'machine', 'security', 'learnings')['now'], 'off')

    def test_a_connected_ai_from_key_to_removal(self):
        with self.store.connect() as db:
            ai_access.ensure(db)
            made = ai_access.new_key(db, 'Robin Example', 'read', 'work', '7d')
            level = last(db, 'ai_connection', made['id'], 'level')
            self.assertEqual((level['now'], level['scope'], level['grantor'], level['kind']), ('read', 'work', 'owner', 'ai'))
            self.assertTrue(level['until'] > NOW.isoformat())
            ai_access.change(db, made['id'], level='draft', messages=True)
            self.assertEqual((last(db, 'ai_connection', made['id'], 'level')['was'], last(db, 'ai_connection', made['id'], 'level')['now']), ('read', 'draft'))
            self.assertEqual(last(db, 'ai_connection', made['id'], 'messages')['now'], 'on')
            ai_access.turn_off(db, made['id'])
            self.assertEqual(last(db, 'ai_connection', made['id'], 'level')['now'], 'off')
            ai_access.remove(db, made['id'])
            self.assertEqual(last(db, 'ai_connection', made['id'], 'level')['change'], 'removed')
            said = json.dumps(rows(db))
        self.assertNotIn(made['key'], said)
        self.assertNotIn(ai_access.digest(made['key']), said)
        self.assertNotIn('Robin', said)

    def test_follow_ups_and_send_without_asking(self):
        with self.store.connect() as db:
            board = db.execute("INSERT INTO boards(name,stages,source,created_at) VALUES('Deals',?,'owner',?)",
                               (json.dumps([{'name': 'Lead'}, {'name': 'Won'}]), NOW.isoformat())).lastrowid
            follow_ups.save(db, 'board', board, {'on': True, 'auto': True}, NOW.isoformat())
            auto = last(db, 'board', board, 'follow_ups_auto')
            self.assertEqual((auto['now'], auto['kind'], auto['grantor']), ('on', 'standing', 'owner'))
            follow_ups.save(db, 'board', board, {'on': True, 'auto': False}, NOW.isoformat())
            auto = last(db, 'board', board, 'follow_ups_auto')
            self.assertEqual((auto['was'], auto['now'], auto['version']), ('on', 'off', 2))

    def test_fleet_rules_a_team_graph_and_the_network(self):
        with self.store.connect() as db:
            fleet.ensure(db)
        with self.store.connect() as db:
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': 'fl_work', 'kind': 'work', 'name': 'Acme Rockets', 'security': {'level': 'careful'}}]}),))
            self.assertGreater(grant_history.meta_saved(db, 'directory'), 0)
            self.assertEqual(grant_history.meta_saved(db, 'brief'), 0)  # not a permission
            self.assertEqual((last(db, 'fleet', 'fl_work', 'member')['now'], last(db, 'fleet', 'fl_work', 'member')['grantor']), ('work', 'system'))
            self.assertEqual((last(db, 'fleet', 'fl_work', 'level')['now'], last(db, 'fleet', 'fl_work', 'level')['grantor']), ('careful', 'admin'))
            db.execute("INSERT INTO fleet_rules(fleet,member_id,kind,rule,details,updated_at) VALUES('fl_work','*','relationships','always',1,?)", (NOW.isoformat(),))
            db.execute("INSERT INTO fleet_scopes(fleet,member_id,kind,scope,updated_at) VALUES('fl_work','*','relationships',?,?)",
                       (json.dumps({'only': ['Acme Rockets', 'Robin Example'], 'never': [], 'work_only': True}), NOW.isoformat()))
            grant_history.note(db, 'fleet', 'owner', 'test')
            rule = last(db, 'fleet', 'fl_work', 'rule:relationships:*')
            self.assertEqual((rule['now'], rule['scope'], rule['kind'], rule['grantor']), ('always', 'work', 'sharing', 'owner'))
            said = last(db, 'fleet', 'fl_work', 'scope:relationships:*')['now']  # counts and a keyed fingerprint, never the terms
            self.assertRegex(said, r'^only:2,never:0,work_only:on,lists:[0-9a-f]{6}-[0-9a-f]{16}$')
            for key, value in (('graph_pause:fl_work', {'on': True, 'by': 'fm_admin'}), ('graph_conn:fl_work', {'work': False}), ('network', {'find': True, 'discoverable': False})):
                db.execute('INSERT OR REPLACE INTO fleet_meta(key,value) VALUES(?,?)', (key, json.dumps(value)))
                grant_history.meta_saved(db, key)
            self.assertEqual((last(db, 'fleet', 'fl_work', 'team_graph')['now'], last(db, 'fleet', 'fl_work', 'team_graph')['grantor']), ('on', 'admin'))
            mine = last(db, 'fleet', 'fl_work', 'team_graph:work')
            self.assertEqual((mine['now'], mine['account_id'], mine['grantor']), ('off', 'work', 'owner'))
            self.assertEqual(last(db, 'machine', 'network', 'discoverable')['now'], 'off')

    def test_no_secret_no_name_and_no_words_get_in(self):
        onboarding.save(self.config_path, self.config)
        with self.store.connect() as db:
            fleet.ensure(db)
        with self.store.connect() as db:
            ai_access.ensure(db)
            made = ai_access.new_key(db, 'Robin Example', 'read', 'both', '1d')
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('directory',?)", (json.dumps({'fleets': [{'id': 'fl_work', 'kind': 'work', 'name': 'Acme Rockets'}]}),))
            grant_history.meta_saved(db, 'directory')
            said = json.dumps(rows(db)) + json.dumps([list(r) for r in db.execute('SELECT * FROM action_grants')])
            names = {r[1] for table in ('grant_history', 'action_grants') for r in db.execute(f'PRAGMA table_info({table})')}
        for secret in (*SECRETS, made['key'], ai_access.digest(made['key'])):
            self.assertNotIn(secret, said)
        self.assertFalse({n for n in names if re.search('token|secret|credential|password|key', n)})
        for wordy in ('a few words here', 'sam@acme.example', 'Acme Rockets', 'x' * 200, {'a': 1}, ['a']):
            self.assertEqual(grant_history.code(wordy), 'set')
        self.assertEqual([grant_history.code(v) for v in (True, False, 7, 'ask', None)], ['on', 'off', '7', 'ask', None])


class Linked(Base):
    def test_grant_act_revoke_the_step_still_names_its_grant(self):
        onboarding.save(self.config_path, self.config)
        sid, rev = self.card()
        self.pin.move(minutes=5)
        acted = self.pin.at.isoformat()
        self.store.confirm_action(sid, rev, 'tap-1', 'dashboard')
        job = self.job(sid)
        with self.store.connect() as db:
            before = grant_history.of_action(db, job['id'])
            links = db.execute('SELECT grant_kind,grant_id,grant_version,account_id,suggestion_id FROM action_grants WHERE job_id=?', (job['id'],)).fetchall()
        named = {(g['target_kind'], g['target_id'], g['setting']): g for g in before}
        self.assertEqual(named[('account', 'work', 'connected')]['now'], 'gmail')
        self.assertEqual(named[('account', 'work', 'actions')]['now'], 'on')
        self.assertEqual(named[('machine', 'security', 'level')]['now'], 'standard')
        self.assertNotIn(('account', 'home', 'connected'), named)  # another account's grant is not this step's
        self.assertTrue(all(link[1] and link[2] >= 1 and link[4] == sid for link in links))  # a row per grant, with its id and version
        self.assertEqual({link[3] for link in links}, {'work', ''})
        # Revoked afterwards: the account's actions go off, then the account goes
        self.pin.move(hours=1)
        self.config['accounts'][0]['actions'] = False
        onboarding.save(self.config_path, self.config)
        self.pin.move(hours=1)
        self.config['accounts'] = [dict(HOME)]
        onboarding.save(self.config_path, self.config)
        with self.store.connect() as db:
            self.assertEqual(grant_history.of_action(db, job['id']), before)  # the step still names the grant that held
            self.assertEqual(grant_history.held_at(db, 'account', 'work', 'actions', acted)['now'], 'on')
            self.assertIsNone(grant_history.held_at(db, 'account', 'work', 'actions', self.pin.at.isoformat()))
            self.assertEqual(last(db, 'account', 'work', 'connected')['change'], 'removed')
            count = len(rows(db))
        # A replay (the same state told again, a restart's look) leaves it revoked
        onboarding.save(self.config_path, self.config)
        self.assertEqual(grant_history.reconcile(self.store.connect, self.config), 0)
        with self.store.connect() as db:
            self.assertEqual(len(rows(db)), count)
            self.assertEqual(last(db, 'account', 'work', 'connected')['change'], 'removed')

    def test_a_step_nobody_tapped_names_its_standing_approval(self):
        onboarding.save(self.config_path, self.config)
        with self.store.connect() as db:
            action = {'kind': 'merge', 'revision': 'r1'}
            self.assertEqual(grant_history.link_action(db, 'job-fix', 'todo-fix', action, {'kind': 'self_fix'}, NOW.isoformat()), 4)
            self.assertEqual({g['setting'] for g in grant_history.of_action(db, 'job-fix')}, {'level', 'self_fix_auto', 'self_fix_auto_push', 'self_fix_push'})
            self.assertEqual(grant_history.link_action(db, 'job-fix', 'todo-fix', action, {'kind': 'self_fix'}, NOW.isoformat()), 4)  # told twice: the same links
            self.assertEqual(db.execute("SELECT count(*) FROM action_grants WHERE job_id='job-fix'").fetchone()[0], 4)

    def test_what_was_never_recorded_is_not_linked(self):
        sid, rev = self.card()  # config.json was never told here: the account has no recorded grant
        self.store.confirm_action(sid, rev, 'tap-1', 'dashboard')
        with self.store.connect() as db:
            self.assertEqual([g['setting'] for g in grant_history.of_action(db, self.job(sid)['id'])], ['level'])


class NotAnAuthority(Base):
    """Current policy stays the only authority: the history is written and never read to decide."""
    WRITES = {'ensure', 'note', 'meta_saved', 'config_saved', 'reconcile', 'link_action', 'link_ai_call', 'forget_work', 'note_restore'}
    # A restore only: a snapshot holds settings older than the history, so machine/backup/core.py carries the newest rows in its
    # journal and takes back what they say was removed or turned off (never turns anything on). Nowhere else.
    RESTORE = ('machine/backup/core.py', {'newest', 'held', 'config_default'})

    def test_no_code_reads_the_history_or_uses_what_a_write_returns(self):
        problems = []
        for path in arch.python_files(tests=False):
            if path == 'machine/grant_history.py':
                continue
            tree = ast.parse((arch.ROOT / path).read_text(encoding='utf-8'))
            statements = {id(n.value) for n in ast.walk(tree) if isinstance(n, ast.Expr)}
            for node in ast.walk(tree):
                restore = path == self.RESTORE[0] and getattr(node, 'attr', None) in self.RESTORE[1]
                if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == 'grant_history' and node.attr not in self.WRITES and not restore:
                    problems.append(f'{path}:{node.lineno} reads grant_history.{node.attr}')
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name)
                        and node.func.value.id == 'grant_history' and id(node) not in statements
                        and not (path == self.RESTORE[0] and node.func.attr in self.RESTORE[1])):
                    problems.append(f'{path}:{node.lineno} uses what grant_history.{node.func.attr} returns')
                if isinstance(node, ast.ImportFrom) and node.module in ('grant_history', 'machine.grant_history'):
                    problems.append(f'{path}:{node.lineno} imports names from grant_history: call it as grant_history.<name>')
            if path in ('machine/export/inventory.py', 'machine/export/coverage.py'):
                continue  # the export's lists of every table
            for line, text in arch.answers(path)['strings']:
                if re.search(r'\b(grant_history|action_grants)\b', text) and arch.SQL_WORD.search(text.upper()) or re.search(r'\b(FROM|JOIN)\s+(grant_history|action_grants)\b', text):
                    problems.append(f'{path}:{line} has SQL on the grant history')
        self.assertEqual(problems, [], 'grant_history is a record: today\'s settings decide, never its rows')

    def test_a_step_goes_the_same_with_the_history_empty_revoked_or_gone(self):
        onboarding.save(self.config_path, self.config)
        outcomes = []
        for n, prepare in enumerate(('DELETE FROM action_grants', 'DELETE FROM grant_history',
                                     "UPDATE grant_history SET change='removed',now=NULL", 'DROP TABLE action_grants', 'DROP TABLE grant_history'), start=1):
            with self.store.connect() as db:
                db.execute(prepare)
            sid, rev = self.card(n)
            outcomes.append(self.store.confirm_action(sid, rev, f'tap-{n}', 'dashboard')['status'])
            self.assertEqual(self.job(sid)['status'], 'queued')
        self.assertEqual(outcomes, ['queued'] * 5)

    def test_an_older_database_without_the_tables_works_as_before(self):
        with self.store.connect() as db:
            db.execute('DROP TABLE grant_history')
            db.execute('DROP TABLE action_grants')
            security_levels.set_pref(db, 'notify_text', 'off')
            self.assertEqual(security_levels.pref(db, 'notify_text'), 'off')
            self.assertEqual(grant_history.note(db, 'security', 'owner'), 0)
            self.assertEqual(grant_history.link_action(db, 'j', 's', {'account_id': 'work'}, None), 0)
            self.assertEqual(grant_history.forget_work(db), 0)
        onboarding.save(self.config_path, self.config)
        self.assertEqual(grant_history.reconcile(self.store.connect, self.config), 0)
        self.assertEqual(json.loads(self.config_path.read_text())['accounts'][0]['id'], 'work')

    def test_a_save_never_fails_or_makes_a_database_for_the_record(self):
        missing = self.path.with_name('nowhere.sqlite')
        onboarding.save(self.config_path, {**self.config, 'database': str(missing)})
        self.assertFalse(missing.exists())
        onboarding.save(self.config_path, {'accounts': 'broken'})
        grant_history.config_saved('not json', {'database': str(self.path), 'accounts': [None, 7]})
        self.assertEqual(grant_history.config_saved(None, {'database': str(self.path), 'accounts': {'not': 'a list'}}), 0)  # logged, never raised
        with self.store.connect() as db:
            self.assertEqual(rows(db, "target_kind='account'"), [])


class Deleted(Base):
    def test_work_removal_leaves_nothing_of_the_company(self):
        onboarding.save(self.config_path, self.config)
        with self.store.connect() as db:
            fleet.ensure(db)
        with self.store.connect() as db:
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': 'fl_work', 'kind': 'work'}, {'id': 'fl_family', 'kind': 'family'}]}),))
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('graph_conn:fl_work',?)", (json.dumps({'work': True}),))
            grant_history.meta_saved(db, 'directory')
        work, home = self.card(1, 'work'), self.card(2, 'home')
        for n, (sid, rev) in enumerate((work, home)):
            self.store.confirm_action(sid, rev, f'tap-{n}', 'dashboard')
        work_removal.purge(self.config, ['work'], self.store)
        with self.store.connect() as db:
            self.assertEqual(rows(db, "account_id='work' OR target_id='work'"), [])
            self.assertEqual(rows(db, "target_kind='fleet' AND scope='work'"), [])
            self.assertEqual(db.execute("SELECT count(*) FROM action_grants WHERE account_id='work' OR suggestion_id=?", (work[0],)).fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM action_grants WHERE grant_id NOT IN (SELECT id FROM grant_history)').fetchone()[0], 0)
            self.assertTrue(rows(db, "account_id='home'"))  # Personal stays
            self.assertTrue(rows(db, "target_id='fl_family'"))
            self.assertTrue(db.execute('SELECT count(*) FROM action_grants WHERE suggestion_id=?', (home[0],)).fetchone()[0])

    def test_leaving_one_work_fleet_keeps_another_work_fleets_history(self):
        left, stays = 'fl_' + 'a' * 16, 'fl_' + 'b' * 16
        with self.store.connect() as db:
            fleet.ensure(db)
            db.execute("INSERT INTO fleet_meta(key,value) VALUES('directory',?)",
                       (json.dumps({'fleets': [{'id': left, 'kind': 'work'}, {'id': stays, 'kind': 'work'}]}),))
            grant_history.meta_saved(db, 'directory')
            self.assertTrue(rows(db, f"target_id='{left}'") and rows(db, f"target_id='{stays}'"))
        work_removal.purge(self.config, ['work'], self.store, fleets=[left])
        with self.store.connect() as db:
            self.assertEqual(rows(db, f"target_id='{left}'"), [])
            self.assertTrue(rows(db, f"target_id='{stays}'"))
        work_removal.purge(self.config, ['work'], self.store)  # no id (a control plane from before): every Work Fleet's
        with self.store.connect() as db:
            self.assertEqual(rows(db, "target_kind='fleet' AND scope='work'"), [])


# --- the contract: a writer of a covered setting reports it ---------------------------------------------------------

# Functions that write a covered table without changing a permission in it: (file, function) -> why
NO_GRANT = {
    ('machine/ai_access.py', 'used'): 'the time a connection was last used',
    ('machine/ai_access.py', 'ensure'): "a connection's shown name only (human_name), never its access",
    ('machine/fleet/core.py', 'ensure'): 'a one-time migration of 2026-10 (Off became Never): where it still runs, the start\'s look records it as found',
    ('machine/fleet/core.py', 'fold_rules'): 'a one-time migration (rules per Fleet): where it still runs, the start\'s look records it as found',
    ('machine/people/follow_ups.py', 'rename_stages'): "a board's renamed stages: on and Send without asking stay as they were",
    ('machine/sources/enrichment.py', 'set_pref'): "another module's progress note kept in enrich_prefs, never the people switch",
    ('machine/sources/enrichment.py', 'people_due'): 'a progress note (people_backfill)',
    ('machine/sources/enrichment.py', 'backfill_since'): 'a progress note (people_backfill)',
    ('machine/sources/enrichment.py', 'facts_from_signals'): 'a progress note',
    ('linkedin_sequences.py', 'keep_trouble'): 'how its reads go (tries, times): on, paused and its approval stay as they were',
    ('linkedin_sequences.py', '_move_welcome'): "a one-time migration (the LinkedIn welcome became the first sequence): "
                                                'its approval as it was, still read at the same target',
}
# config.json's writers that do not go through onboarding.save or save_hours: (file, function) -> why it is still recorded
CONFIG_WRITERS = {
    ('onboarding.py', 'save'): 'reports it (config_saved)',
    ('machine/app/card_chat.py', 'save_hours'): 'reports it (config_saved)',
    ('installer.py', 'setup_config'): 'the first config.json, before the service ever started: its first start records it (reconcile)',
    ('installer.py', 'activate'): 'the installer turning delivery on, service stopped: the next start records it (reconcile)',
    ('machine/setup/open_setup.py', 'no_first_look'): 'only turns the first look off, no permission changes, and the service starts again after it',
    ('machine/export/moving.py', '_publish'): 'an import onto a new computer, service stopped: the next start records it (reconcile)',
}
REPORTS = {'note', 'meta_saved', 'config_saved'}


def functions(path):
    """(name, node) of every function in a file, innermost first for a line."""
    return [(n.name, n) for n in arch.nodes(path) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]


def enclosing(path, line):
    inside = [(n.end_lineno - n.lineno, name, n) for name, n in functions(path) if n.lineno <= line <= n.end_lineno]
    return min(inside, key=lambda found: found[0])[1:] if inside else ('<module>', None)


def reports(node):
    return node is not None and any(isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == 'grant_history' and n.attr in REPORTS
                                    for n in ast.walk(node))


class Contract(unittest.TestCase):
    def test_every_writer_of_a_covered_table_reports_its_change(self):
        problems, seen = [], set()
        for path in arch.python_files(tests=False):
            if path == 'machine/grant_history.py' or path.split('/')[0] in ('sandbox', 'evals', 'scripts'):
                continue
            for line, text in arch.answers(path)['strings']:
                for m in arch.WRITE.finditer(text):
                    table = m.group(1) or m.group(2)
                    if table not in grant_history.TABLES:
                        continue
                    name, node = enclosing(path, line)
                    seen.add((path, name))
                    if (path, name) not in NO_GRANT and not reports(node):
                        problems.append(f'{path}:{line} {name}() writes {table} without grant_history.note')
        self.assertEqual(problems, [], 'a permission changed here: report it with grant_history.note(db, source, by, basis) '
                                       'after the write, or say in NO_GRANT why it is none')
        self.assertEqual(sorted(set(NO_GRANT) - seen), [], 'an exemption that no longer writes a covered table: remove it')

    def test_every_writer_of_config_json_is_known(self):
        found = set()
        for path in arch.python_files(tests=False):
            if path.split('/')[0] in ('sandbox', 'evals', 'scripts'):
                continue
            if 'dump' not in (arch.ROOT / path).read_text(encoding='utf-8'):
                continue
            for node in arch.nodes(path):
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in ('dumps', 'dump') and node.args
                        and isinstance(node.args[0], ast.Name) and node.args[0].id == 'config'):
                    found.add((path, enclosing(path, node.lineno)[0]))
        self.assertEqual(sorted(found - set(CONFIG_WRITERS)), [], 'a new writer of config.json: save through onboarding.save, or say here how its '
                                                                'permission changes reach grant_history')
        for path, name in (('onboarding.py', 'save'), ('machine/app/card_chat.py', 'save_hours')):
            self.assertTrue(reports(dict(functions(path))[name]), f'{path} {name}() no longer reports to grant_history')

    def test_the_contract_catches_a_writer_that_skips_it(self):
        source = "def set_quietly(db):\n    db.execute(\"UPDATE fleet_rules SET rule='always'\")\n"
        tree = ast.parse(source)
        self.assertFalse(reports(tree.body[0]))
        self.assertTrue(any(m.group(2) in grant_history.TABLES for m in arch.WRITE.finditer("UPDATE fleet_rules SET rule='always'")))
        told = ast.parse(source + "    grant_history.note(db, 'fleet', 'owner', 'set_quietly')\n")
        self.assertTrue(reports(told.body[0]))

    def test_every_covered_table_has_a_reader_and_every_reader_owns_its_targets(self):
        self.assertLessEqual(set(grant_history.TABLES.values()), set(grant_history.SOURCES))
        owned = [pair for _, pairs, _ in grant_history.SOURCES.values() for pair in pairs]
        self.assertEqual(len(owned), len(set(owned)), 'two readers own one target: each would record the other as removed')


if __name__ == '__main__':
    unittest.main()
