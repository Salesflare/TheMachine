"""One connection per account at a service (machine/fleet/same_account.py): signing in again renews the one that is here,
and a Notion workspace that is here twice from before becomes one, with every to-do, draft and decision. Notion is the
stand-in of test_connector_notion; no live calls."""
import copy
import json
import types
from pathlib import Path
from unittest import mock

import next_actions
import onboarding
from connectors import notion
from machine.fleet import left_accounts, same_account
import test_connector_notion as stand_in
from test_connector_notion import OTHER, OWNER, SIGNIN, comment, page, text

PROMPT = notion.SETUP['secret']
AGAIN = {**SIGNIN, 'access_token': 'ntn_fixture_again', 'refresh_token': 'ntn_fixture_later'}
ELSEWHERE = {**AGAIN, 'workspace_id': 'e' * 32, 'workspace_name': 'Other Team'}


class Base(stand_in.NotionTests):
    def setUp(self):
        super().setUp()
        self.path = self.dir / 'config.json'
        self.config.update(accounts=[], credentials={'google-broker': str(self.dir / 'broker')}, review_worker={'enabled': False})
        self.path.write_text(json.dumps(self.config))

    def sign_in(self, signin, another=True):
        self.api.token = signin['access_token']
        return onboarding.connect_delivered(self.path, {'source': 'notion', 'another': another, 'secrets': {PROMPT: json.dumps(signin, separators=(',', ':')).replace(' ', '\\u0020')}})

    def saved(self):
        return json.loads(self.path.read_text())


for name in [n for n in dir(stand_in.NotionTests) if n.startswith('test_')]:  # its own tests ran in its own file
    setattr(Base, name, None)


class SignedInAgain(Base):
    def test_the_same_workspace_renews_the_connection_that_is_here(self):
        self.sign_in(SIGNIN)
        before = self.saved()
        account = before['accounts'][0]
        account.update(boundary='work:Example', boundary_by='owner', exclude=[{'title': 'Diary'}])
        self.path.write_text(json.dumps(before))
        self.assertTrue(self.sign_in(AGAIN)['ok'])
        after = self.saved()
        self.assertTrue(after['accounts'][0].pop('connected_at'))  # history walks once more: pages picked now, older ones too
        self.assertEqual(after['accounts'], [account])
        self.assertEqual(after['credentials'], before['credentials'])
        self.assertEqual(json.loads(Path(after['credentials'][account['credential']]).read_text())['access_token'], 'ntn_fixture_again')
        self.assertEqual([p.name for p in self.dir.glob('notion*.env')], [Path(after['credentials'][account['credential']]).name])  # no key left behind

    def test_another_workspace_is_a_second_connection_and_each_renews_its_own(self):
        self.sign_in(SIGNIN)
        self.sign_in(ELSEWHERE)
        two = self.saved()['accounts']
        self.assertEqual([len({a[k] for a in two}) for k in ('id', 'credential', 'workspace_id')], [2, 2, 2])
        self.sign_in({**ELSEWHERE, 'access_token': 'ntn_fixture_third'})
        after = self.saved()
        self.assertEqual([{k: v for k, v in a.items() if k != 'connected_at'} for a in after['accounts']], two)
        self.assertEqual(['connected_at' in a for a in after['accounts']], [False, True])
        token = [json.loads(Path(after['credentials'][a['credential']]).read_text())['access_token'] for a in two]
        self.assertEqual(token, ['ntn_fixture_access', 'ntn_fixture_third'])

    def test_who_reads_the_same_account(self):
        def same(one, other):
            return same_account.same({'id': 'a', **one}, {'id': 'b', **other})
        for service, who in (('linear', {'workspace_id': 'w', 'member_id': 'm'}), ('todoist', {'member_id': '7'}), ('shortcut', {'workspace': 'example'}),
                             ('intercom', {'workspace_id': 'w', 'admin_id': '1'}), ('fireflies', {'email': 'owner@example.com'}), ('github', {'login': 'owner'}),
                             ('trello', {'board': 'b1'}), ('notion', {'workspace_id': 'w', 'member_id': 'm'})):
            self.assertTrue(same({'service': service, **who}, {'service': service, **who}), service)
            self.assertFalse(same({'service': service, **who}, {'service': service, **{k: v + 'x' for k, v in who.items()}}), service)
            self.assertFalse(same({'service': service, **who}, {'service': service, **who, 'shared': {'fleet': 'f', 'grant': 'g'}}), service)
        # a person is the same one in every Notion workspace: without the workspace nobody can say
        self.assertFalse(same({'service': 'notion', 'member_id': 'm'}, {'service': 'notion', 'member_id': 'm', 'workspace_id': 'w'}))

    def test_a_second_account_never_starts_with_who_the_first_one_is(self):
        first = {'id': 'todoist', 'service': 'todoist', 'transport': 'api', 'boundary': 'work:Example', 'credential': 'todoist', **{f: 'x' for f in ('member_id', 'member_email')}}
        made = onboarding.new_account({'accounts': [first], 'credentials': {}, 'database': self.config['database']}, 'todoist')
        self.assertFalse({'member_id', 'member_email'} & set(made))


class Double(Base):
    """The workspace is here twice, both read, and each has a to-do of its own."""
    def setUp(self):
        super().setUp()
        self.old = {**copy.deepcopy(notion.SETUP['account']), 'id': 'notion', 'credential': 'notion', 'workspace_id': 'd' * 32, 'member_id': OWNER,
                    'workspace_name': 'Example Team', 'boundary': 'work:Example', 'boundary_by': 'owner', 'exclude': [{'title': 'Diary'}]}
        self.new = {**self.old, 'id': 'notion-2', 'credential': 'notion-2', 'boundary': 'work:Example', 'exclude': [{'title': 'Payroll'}]}
        self.new.pop('boundary_by')
        (self.dir / 'notion').write_text(json.dumps(SIGNIN))
        (self.dir / 'notion-2').write_text(json.dumps(AGAIN))
        self.config['accounts'] = [self.old, self.new]
        self.config['credentials'].update({'notion': str(self.dir / 'notion'), 'notion-2': str(self.dir / 'notion-2')})
        self.path.write_text(json.dumps(self.config))
        self.app = types.SimpleNamespace(config=self.config, config_path=self.path, store=self.store)
        self.read(self.old, SIGNIN)
        self.api.pages['ab' * 16] = page('ab' * 16, 'Only the second one saw this', OWNER)
        self.read(self.new, AGAIN)

    def read(self, account, signin):
        self.api.token = signin['access_token']
        self.assertTrue(notion.sync(self.store, self.config, account, self.helpers))

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def todo(self, name, account, action=None):
        events = [r[0] for r in self.rows("SELECT id FROM events WHERE account_id=? AND kind='notion.comment'", account)][:1]
        if action:
            action = {**action, 'account_id': account}
            action['revision'] = 'r' * 12
        with self.store.connect() as db:
            db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,next_action) VALUES(?1,?1,?1,?2,?3,?4,?5,?6)',
                       (name, 'Body', json.dumps(events), json.dumps([account]), '2026-11-15T12:00:00+00:00', action and next_actions.canonical(action)))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?1,?1,'later','','dashboard','2026-11-15T12:00:00+00:00')", (name,))

    def test_they_become_one_with_every_to_do_draft_and_setting(self):
        reply = {'kind': 'notion', 'label': 'Reply', 'body': 'June works.'}
        self.todo('first', 'notion')
        self.todo('second', 'notion-2', reply)
        both = {s for s, in self.rows('SELECT source_id FROM events')}
        kept = dict(self.rows("SELECT source_id,id FROM events WHERE account_id='notion'"))
        self.assertEqual(same_account.join_doubles(self.app), 1)
        self.assertEqual({s for s, in self.rows('SELECT source_id FROM events')}, both)  # nothing lost
        self.assertEqual(self.rows('SELECT source_id,count(*) FROM events GROUP BY 1 HAVING count(*)>1'), [])  # nothing twice
        self.assertEqual({a for a, in self.rows('SELECT DISTINCT account_id FROM events')}, {'notion'})
        now = dict(self.rows('SELECT source_id,id FROM events'))
        for table, in self.rows("SELECT m.name FROM sqlite_master m JOIN pragma_table_info(m.name) c WHERE m.type='table' AND c.name='event_id' AND m.name<>'graph_touched'"):  # that one: what the Graph reads next, a message that went too
            with self.store.connect() as db:  # search, the Graph and the rest hold nothing of a copy that went
                self.assertEqual([r[0] for r in db.execute(f'SELECT event_id FROM "{table}" WHERE event_id NOT IN (SELECT id FROM events)')], [], table)
        self.assertEqual(sorted(i for i, in self.rows('SELECT rowid FROM event_search')), sorted(now.values()))
        self.assertEqual({s: now[s] for s in kept}, kept)  # the older one's copies stay
        todos = {i: (json.loads(e), json.loads(a), n and json.loads(n)) for i, e, a, n in self.rows('SELECT id,event_ids,account_ids,next_action FROM suggestions')}
        self.assertEqual(todos['first'][:2], todos['second'][:2])  # the same comment, once
        self.assertEqual(todos['first'][1], ['notion'])
        action = todos['second'][2]
        self.assertEqual((action['account_id'], action['body']), ('notion', 'June works.'))
        self.assertEqual(len(self.rows('SELECT 1 FROM decisions')), 2)
        saved = self.saved()
        self.assertEqual([a['id'] for a in saved['accounts']], ['notion'])
        self.assertEqual((saved['accounts'][0]['boundary_by'], saved['accounts'][0]['exclude']), ('owner', [{'title': 'Diary'}, {'title': 'Payroll'}]))
        self.assertNotIn('notion-2', saved['credentials'])
        self.assertFalse((self.dir / 'notion-2').exists())
        self.assertEqual(json.loads((self.dir / 'notion').read_text())['access_token'], 'ntn_fixture_again')
        self.assertIs(self.config['accounts'], self.app.config['accounts'])
        self.assertEqual(same_account.join_doubles(self.app), 0)
        self.assertEqual(left_accounts.everyone(saved), [])  # not one the owner disconnected

    def test_the_next_read_goes_on_and_brings_nothing_in_again(self):
        same_account.join_doubles(self.app)
        before = self.rows('SELECT id,version FROM events ORDER BY id')
        self.read(self.config['accounts'][0], AGAIN)
        self.assertEqual(self.rows('SELECT id,version FROM events ORDER BY id'), before)
        self.api.comments[next(iter(self.api.comments))].append(comment('c9', '0c' * 16, OTHER, [text('And July?')], at='2026-11-16T11:00:00.000Z'))
        self.api.pages[next(iter(self.api.comments))]['last_edited_time'] = '2026-11-16T11:00:00.000Z'
        self.read(self.config['accounts'][0], AGAIN)
        after = self.rows('SELECT id,version FROM events ORDER BY id')
        self.assertEqual([i for i, _ in after[:len(before)]], [i for i, _ in before])
        self.assertEqual(len(after), len(before) + 1)

    def test_a_stop_before_the_settings_were_saved_is_done_again(self):
        self.todo('second', 'notion-2', {'kind': 'notion', 'label': 'Reply', 'body': 'June works.'})
        with mock.patch.object(onboarding, 'save', side_effect=OSError), self.assertRaises(OSError):
            same_account.join_doubles(self.app)
        self.assertEqual(len(self.config['accounts']), 2)
        self.assertEqual(same_account.join_doubles(self.app), 1)
        self.assertEqual(json.loads((self.dir / 'notion').read_text())['access_token'], 'ntn_fixture_again')
        self.assertEqual(json.loads(self.rows('SELECT next_action FROM suggestions')[0][0])['account_id'], 'notion')

    def test_an_approved_send_goes_first(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) VALUES('j','s','r',?,'queued','x','x','a','dashboard','m')",
                       (json.dumps({'kind': 'notion', 'account_id': 'notion-2'}),))
        self.assertEqual(same_account.join_doubles(self.app), 0)
        self.assertEqual(len(self.saved()['accounts']), 2)
        with self.store.connect() as db:
            db.execute("UPDATE action_jobs SET status='sent'")
        self.assertEqual(same_account.join_doubles(self.app), 1)

    def test_an_older_sign_in_that_read_last_stays(self):
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET last_success='2099-01-01T00:00:00+00:00' WHERE account_id='notion'")
        same_account.join_doubles(self.app)
        self.assertEqual(json.loads((self.dir / 'notion').read_text())['access_token'], 'ntn_fixture_access')
        self.assertEqual(self.saved()['accounts'][0]['id'], 'notion')

    def test_one_shared_with_a_fleet_is_left_alone(self):
        self.old['shared'] = {'fleet': 'f1', 'origin': True}
        self.assertEqual(same_account.join_doubles(self.app), 0)


if __name__ == '__main__':
    import unittest
    unittest.main()
