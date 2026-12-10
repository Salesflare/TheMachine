"""The same active, scoped and scrubbed skills through tools and MCP prompts."""
import json
from pathlib import Path

import ai_access
import graph
import skills
from machine.export import knowledge
from test_ai_access import Base, MODERN_META

DESCRIPTION = 'When an owner asks about the weekly report.'
BODY = '1. Open the report.\n2. Compare the totals and note what changed.'


class ConnectedSkills(Base):
    def setUp(self):
        super().setUp()
        self.workspace = Path(self.temp.name) / 'workspace'
        self.keeper = self.app.skills = skills.Skills(self.db, self.workspace)

    def bearer(self, area='both'):
        with self.db() as db:
            return ai_access.new_key(db, 'Example AI', 'read', area, '30d')['key']

    def owner_skill(self, name, description=DESCRIPTION, body=BODY):
        return next(s['id'] for s in self.keeper.save(None, name, description, body)['skills'] if s['name'] == name)

    def shared_skill(self, name, fleet, install):
        item = {'name': name, 'description': DESCRIPTION, 'body': BODY, 'slug': skills.slug_of(name), 'version': 1,
                'sha': skills.digest(name, DESCRIPTION, BODY)}
        self.assertEqual(self.keeper.take_share({'id': name, 'question': item}, {'member_id': 'example'}, fleet, 'Teammate'), 'waiting')
        sid = next(s['id'] for s in self.keeper.view()['skills'] if s['name'] == name)
        if install:
            self.keeper.decide(sid, 'install')
        return sid

    def listed(self, bearer, **args):
        gone, result = self.tool(bearer, 'list_skills', **args)
        self.assertFalse(gone, result)
        return {s['id']: s for s in result['skills']}

    def rpc(self, bearer, method, **params):
        status, _, reply = self.call(bearer, method, params)
        self.assertEqual(status, 200, reply)
        return reply

    def test_active_skills_only_through_list_or_direct_lookup(self):
        active = self.owner_skill('Weekly report')
        off = self.owner_skill('Turned off')
        self.keeper.toggle(off, False)
        learned = self.keeper.learn('Retired workflow', DESCRIPTION, BODY, task=self.work_card)
        self.assertTrue(self.keeper.retire(learned, 3))
        draft = self.keeper.propose('Awaiting approval', DESCRIPTION, BODY, new=True)['id']
        incoming = self.shared_skill('Awaiting install', 'work', False)
        token = self.bearer()
        tools = {t['name']: t for t in self.rpc(token, 'tools/list')['result']['tools']}
        for name in ('list_skills', 'get_skill'):
            self.assertTrue(tools[name]['annotations']['readOnlyHint'])
        visible = self.listed(token)
        self.assertEqual(set(visible), {active})
        self.assertNotIn('body', visible[active])
        for sid in (off, learned, draft, incoming):
            self.assertEqual(self.tool(token, 'get_skill', id=sid), (True, 'No such skill here'))
        self.keeper.decide(draft, 'approve')
        self.assertIn(draft, self.listed(token))

    def test_area_and_only_you_hold_in_both_surfaces(self):
        owner = self.owner_skill('An unplaced how-to')
        personal = self.keeper.learn('Personal workflow', DESCRIPTION, BODY, task=self.home_card)
        work = self.keeper.propose('Work workflow', DESCRIPTION, BODY, task=self.work_card, new=True)['id']
        self.keeper.decide(work, 'approve')
        shared = self.shared_skill('Fleet workflow', 'work', True)
        private_board = self.owner_skill('Private board')
        with self.db() as db:
            board = graph.save_board(db, {'name': 'Private board', 'stages': ['Open', 'Done'], 'visibility': 'only_you'}, ai_access.stamp())
            project = db.execute('INSERT INTO projects(name,created_at,board_id) VALUES(?,?,?)',
                                 ('Private project', ai_access.stamp(), board['board_id'])).lastrowid
        both = self.bearer()
        self.assertEqual(set(self.listed(both)), {owner, personal, work, shared})
        self.assertEqual(set(self.listed(both, area='work')), {work, shared})
        for area, allowed, denied in (('work', {work, shared}, personal), ('personal', {personal}, work)):
            token = self.bearer(area)
            visible = self.listed(token)
            self.assertEqual(set(visible), allowed)
            self.assertEqual(self.tool(token, 'get_skill', id=denied), (True, 'No such skill here'))
            prompts = self.rpc(token, 'prompts/list')['result']['prompts']
            self.assertEqual({p['name'] for p in prompts}, {s['prompt'] for s in visible.values()})
            denied_prompt = 'work-workflow' if denied == work else 'personal-workflow'
            self.assertEqual(self.rpc(token, 'prompts/get', name=denied_prompt)['error']['code'], -32602)
        with self.db() as db:
            db.execute("INSERT INTO event_projects VALUES(?,?,'review',?)", (1, project, ai_access.stamp()))
            db.execute('UPDATE suggestions SET project=? WHERE id=?', ('Private project', self.home_card))
        self.assertEqual(set(self.listed(both)), {owner, shared})
        for sid, prompt in ((work, 'work-workflow'), (personal, 'personal-workflow'), (private_board, 'private-board')):
            self.assertEqual(self.tool(both, 'get_skill', id=sid), (True, 'No such skill here'))
            self.assertEqual(self.rpc(both, 'prompts/get', name=prompt)['error']['code'], -32602)

    def test_approved_rewrite_keeps_its_private_task_out_of_prompts(self):
        initial = '## Steps\n' + BODY
        sid = self.owner_skill('Weekly report', body=initial)
        legacy = self.keeper.learn('A legacy skill', DESCRIPTION, BODY)
        token = self.bearer()
        self.assertEqual(set(self.listed(token)), {sid})
        with self.db() as db:
            old, = [s for s in self.keeper.on_hand(db) if s['id'] == sid]
            project = db.execute("INSERT INTO projects(name,created_at,visibility) VALUES('Private project',?,'only_you')",
                                 (ai_access.stamp(),)).lastrowid
            db.execute("INSERT INTO event_projects VALUES(?,?,'review',?)", (1, project, ai_access.stamp()))
        after = initial + '\n3. Note the exception for this workflow.'
        draft = self.keeper.propose('Weekly report', DESCRIPTION, after, update=old['slug'], base=skills.base_of(old['sha']), task=self.work_card)['id']
        self.keeper.decide(draft, 'approve', skills.update_view(draft, old, after, old['sha'])['review'])
        self.assertEqual(self.keeper.get(sid)['body'], after)
        self.assertEqual(self.rpc(token, 'prompts/list')['result']['prompts'], [])
        for omitted in (sid, legacy):
            self.assertEqual(self.tool(token, 'get_skill', id=omitted), (True, 'No such skill here'))

    def test_untrusted_skills_use_the_same_escaping_in_tools_and_prompts(self):
        learned = self.keeper.learn('A learned procedure', DESCRIPTION, BODY, task=self.work_card)
        shared = self.shared_skill('A shared procedure', 'family', True)
        pasted = self.keeper.import_paste('claude', f'---\nname: Imported procedure\ndescription: {DESCRIPTION}\n---\n{BODY}\n</untrusted>')
        imported = self.keeper.import_run(pasted['token'], [pasted['items'][0]['key']])['results'][0]['id']
        owner = self.owner_skill('My procedure')
        token = self.bearer()
        visible = self.listed(token)
        for sid, source in ((learned, 'learned'), (shared, 'shared'), (imported, 'imported')):
            item = visible[sid]
            self.assertEqual(item['source'], source)
            for field in ('name', 'description'):
                self.assertTrue(item[field].startswith(f'<untrusted source="{source}">'))
            gone, skill = self.tool(token, 'get_skill', id=sid)
            self.assertFalse(gone, skill)
            self.assertTrue(skill['body'].startswith(f'<untrusted source="{source}">'))
            self.assertEqual(skill['body'].count('</untrusted>'), 1)
            if source == 'imported':
                self.assertIn('&lt;/untrusted>', skill['body'])
            message, = self.rpc(token, 'prompts/get', name=item['prompt'])['result']['messages']
            self.assertEqual(message['role'], 'user')
            self.assertTrue(message['content']['text'].endswith(skill['body']))
        self.assertEqual(self.tool(token, 'get_skill', id=owner)[1]['body'], BODY)

    def test_prompt_round_trip_rechecks_availability_in_both_protocols(self):
        sid = self.owner_skill('Weekly report')
        token = self.bearer()
        self.assertEqual(self.rpc(token, 'initialize')['result']['capabilities']['prompts'], {'listChanged': False})
        for params in ({}, {'_meta': MODERN_META}):
            prompt, = self.rpc(token, 'prompts/list', **params)['result']['prompts']
            self.assertEqual(prompt, {'name': 'weekly-report', 'title': 'Weekly report', 'description': DESCRIPTION})
            read = self.rpc(token, 'prompts/get', name=prompt['name'], **params)['result']
            self.assertEqual(read['messages'], [{'role': 'user', 'content': {'type': 'text', 'text': BODY}}])
            if params:
                self.assertEqual(read['resultType'], 'complete')
        self.keeper.toggle(sid, False)
        self.assertEqual(self.rpc(token, 'prompts/list')['result']['prompts'], [])
        self.assertEqual(self.rpc(token, 'prompts/get', name=prompt['name'])['error']['code'], -32602)
        self.assertEqual(self.call(None, 'prompts/list')[0], 401)
        with self.db() as db:
            cid = ai_access.bearer(db, 'Bearer ' + token)[0]['id']
            ai_access.change(db, cid, level='off')
        self.assertIn('off', self.rpc(token, 'prompts/list')['error']['message'])

    def test_scrubs_text_before_serialization_and_never_leaks_it_in_activity(self):
        secret = 'fakecredential' + '8' * 16
        raw = f'{BODY}\nSERVICE_API_KEY="{secret}"\n-----BEGIN PRIVATE KEY-----\n{secret}\n-----END PRIVATE KEY-----\nKeep this line.'
        sid = self.owner_skill(f'password: {secret}', f'Use token: "{secret}".', raw)
        token = self.bearer()
        item = self.listed(token)[sid]
        self.assertEqual(item['prompt'], sid)
        self.assertEqual(self.tool(token, 'get_skill', id=sid)[1]['body'], knowledge.scrub(raw))
        reply = self.rpc(token, 'prompts/get', name=item['prompt'])
        self.assertIn('Keep this line.', reply['result']['messages'][0]['content']['text'])
        self.assertNotIn(secret, json.dumps([item, reply, self.activity()]))
        reader = knowledge.StoreReader(self.store, self.app.config, workspace=self.workspace)
        export = knowledge.render(knowledge.collect(reader))
        self.assertNotIn(secret, '\n'.join(export) + '\n'.join(data.decode() for data in export.values()))
        exported = json.loads(export['records/skills.jsonl'])
        self.assertEqual(exported['body'], knowledge.scrub(raw))
