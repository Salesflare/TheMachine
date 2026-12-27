"""The skills a run in our own engine is told of are the ones OpenClaw offers (machine/engine/tools/skill_list.py): with an
OpenClaw here, its own list for made-up folders is what ours is compared with."""
import dataclasses
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.people import follow_ups  # noqa: E402
import installer  # noqa: E402
from machine.engine import kinds, runner, tools  # noqa: E402
from machine.engine.tools import owner_settings, skill_list  # noqa: E402
from test_engine_gate import Case, run_of  # noqa: E402

STATE = '.openclaw'
PLACES = (('openclaw-workspace', STATE + '/workspace/skills'), ('agents-skills-project', STATE + '/workspace/.agents/skills'), ('agents-skills-personal', '.agents/skills'),
          ('openclaw-managed', STATE + '/skills'), ('openclaw-workshop', STATE + '/agents/main/agent/workshop-skills'), ('openclaw-extra', 'extra'))


class Skills(Case):
    def setUp(self):
        super().setUp()
        self.config = {'database': self.home + '/data/events.sqlite', 'openclaw_package_dir': self.home + '/package'}
        Path(self.home, 'data').mkdir()
        self.openclaw({'skills': {'load': {'extraDirs': ['~/extra']}}})

    def openclaw(self, found):
        Path(self.home, STATE).mkdir(exist_ok=True)
        Path(self.home, STATE, 'openclaw.json').write_text(json.dumps(found))

    def put(self, folder, name, about='A made-up way of working', more=''):
        file = Path(self.home, folder, 'SKILL.md')
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(f'---\nname: {name}\ndescription: {about}\n{more}---\n\nThe steps of {name}.\n')
        return file

    def listed(self, *rows):
        Path(self.home, 'data/skills-catalog.json').write_text(json.dumps({'at': 1, 'skills': [{'description': 'A made-up way of working', 'modelVisible': True, **r} for r in rows]}))

    def of(self):
        return owner_settings.of(self.config)

    @staticmethod
    def files(text):
        """The file of each skill, as a model puts it together from the text."""
        found, folder = {}, ''
        for line in text.split('\n')[1:]:
            if line.startswith('In '):
                folder = line[3:-1]
            else:
                for one in [line[2:].split(': ')[0]] if line.startswith('- ') else line.split(', '):
                    own, _, name = one.partition(' (')
                    found[name.rstrip(')') or own] = f'{folder}/{own}/SKILL.md'
        return found

    def test_each_source_has_its_folder_and_read_opens_it(self):
        places = {f's-{n}': self.put(f'{folder}/s-{n}', f's-{n}') for n, (_, folder) in enumerate(PLACES)}
        places['deep'] = self.put(PLACES[0][1] + '/group/deep', 'deep')
        places['named'] = self.put(PLACES[0][1] + '/another-folder', 'named')
        for source, folder in (('openclaw-bundled', 'skills'), ('openclaw-custodian', 'custodian-skills')):
            places[source] = self.put(f'package/{folder}/{source}', source)
        real = self.put('package/plugin/of-a-plugin', 'of-a-plugin')
        Path(self.home, STATE, 'plugin-skills').mkdir()
        places['of-a-plugin'] = Path(self.home, STATE, 'plugin-skills/of-a-plugin/SKILL.md')
        places['of-a-plugin'].parent.symlink_to(real.parent)
        self.listed(*({'name': f's-{n}', 'source': source} for n, (source, _) in enumerate(PLACES)), *({'name': n, 'source': 'openclaw-workspace'} for n in ('deep', 'named')),
                    *({'name': n, 'source': n} for n in ('openclaw-bundled', 'openclaw-custodian')), {'name': 'of-a-plugin', 'source': 'openclaw-extra'})
        said = self.of()
        self.assertEqual(self.files(said.skills), {name: str(file) for name, file in places.items()})
        self.assertEqual(said.keeps(['read', 'exec']), [])
        for name, file in self.files(said.skills).items():
            self.assertIn(f'The steps of {name}.', tools.call(run_of(tools=('read',)), 'c', 'read', json.dumps({'path': file})))

    def test_the_skills_of_our_own_connection_are_left_out(self):
        for folder in (STATE + '/skills', STATE + '/workspace/skills'):
            self.put(folder + '/personal-crm', 'personal-crm').write_text('---\nname: personal-crm\ndescription: x\n---\n\nConnect it: https://themachine.computer/help/ai-connections\n')
            self.listed({'name': 'personal-crm', 'source': 'openclaw-workspace' if 'workspace' in folder else 'openclaw-managed'})
            said = self.of()
            self.assertEqual((said.skills, said.keeps(['read', 'exec'])), ('', []))
            self.put(folder + '/personal-crm', 'personal-crm')  # one of the owner's own with that name stays
            self.assertIn('personal-crm', self.of().skills)
            Path(self.home, folder, 'personal-crm/SKILL.md').unlink()

    def test_how_to_use_openclaws_own_browser_is_left_out(self):
        row = {'name': 'browser-automation', 'source': 'openclaw-extra'}
        self.put(STATE + '/plugin-skills/browser-automation', 'browser-automation')
        self.listed(row)
        self.assertEqual(self.of().skills, '')
        mine = self.put(PLACES[0][1] + '/browser-automation', 'browser-automation')  # one the owner wrote under that name stays
        self.listed({**row, 'source': 'openclaw-workspace'})
        self.assertEqual(self.files(self.of().skills), {'browser-automation': str(mine)})

    def test_only_what_openclaw_offers_and_not_what_the_app_names(self):
        for name in ('off', 'there'):
            self.put(f'{PLACES[0][1]}/{name}', name)
        self.put(PLACES[0][1] + '/the-machine/ours', 'ours')
        self.listed({'name': 'off', 'source': 'openclaw-workspace', 'modelVisible': False}, *({'name': n, 'source': 'openclaw-workspace'} for n in ('there', 'ours')))
        said = self.of()
        self.assertEqual((list(self.files(said.skills)), said.keeps(['read', 'exec'])), (['there'], []))
        self.listed()
        self.assertEqual(self.of().skills, '')

    def test_what_we_can_not_follow_keeps_the_run_on_openclaw(self):
        self.assertEqual((self.of().keeps(['read']), self.of().keeps(['web_fetch'])), (['the list of skills is not there yet'], []))
        self.put(PLACES[0][1] + '/there', 'there')
        self.listed({'name': 'there', 'source': 'openclaw-workspace'}, {'name': 'gone', 'source': 'openclaw-workspace'})
        self.assertEqual((self.of().keeps(['read', 'exec']), self.of().skills_there), ([], ['gone']))
        self.put('extra/other', 'other', more='metadata: { "openclaw": { "skillKey": "its-own" } }\n')
        self.listed({'name': 'there', 'source': 'openclaw-workspace'}, {'name': 'off', 'source': 'x', 'modelVisible': False}, {'name': 'other', 'source': 'openclaw-extra'})
        for entries, kept in (({'there': {'apiKey': '${MADE_UP}'}}, True), ({'there': {'env': {'A': 'b'}}}, False), ({'there': {'env': {'A': '${MADE_UP}'}}}, True), ({'there': {'enabled': True}}, False),
                              ({'there': {'apiKey': 'made up', 'enabled': False}}, False), ({'off': {'apiKey': 'made up'}}, False), ({'unknown': {'apiKey': 'made up'}}, False), ({'its-own': {'apiKey': '${MADE_UP}'}}, True), ({'its-own': {'apiKey': 'made up'}}, False), ({'its': {'apiKey': 'made up'}}, False)):
            self.openclaw({'skills': {'load': {'extraDirs': ['~/extra']}, 'entries': entries}})
            self.assertEqual((bool(self.of().keeps(['exec'])), self.of().keeps(['read'])), (kept, []), entries)
            self.assertNotIn('made up', str(self.of().unmapped))

    def test_a_run_that_is_offered_none(self):
        """A review reads files but needs no skills: a list that isn't there doesn't keep it on OpenClaw, an openclaw.json we can't read does."""
        review = kinds.KINDS['review']
        found = owner_settings.of(self.config, None, review.skills)
        self.assertEqual((found.keeps(review.tools), found.skills), ([], ''))
        self.assertNotIn('## Skills', runner.instructions(self.config, dt.datetime(2026, 12, 10, 10, tzinfo=dt.timezone.utc), review, found))
        self.assertEqual(self.of().keeps(['assistant_signals', 'read']), ['the list of skills is not there yet'])
        Path(self.home, STATE, 'openclaw.json').write_text('{broken')
        self.assertEqual(owner_settings.of(self.config, None, review.skills).keeps(review.tools), ['openclaw.json'])

    def test_many_get_shorter_lines_and_none_is_dropped(self):
        about = 'Use this made-up skill when somebody asks for a summary, a table or a plan of the week, with sources, dates and the names of the people in it.'
        for many in (3, 30, 120):
            names = [f'skill-{n}' for n in range(many)]
            for name in names:
                self.put(f'{PLACES[0][1]}/{name}', name, about)
            self.listed(*({'name': n, 'source': 'openclaw-workspace', 'description': about} for n in names))
            said = self.of().skills
            self.assertEqual(sorted(self.files(said)), sorted(names))
            self.assertLessEqual(len(said), skill_list.MOST)
            self.assertEqual(said, self.of().skills)  # the same each time, for the prompt cache

    def test_the_owners_own_keep_their_line_longest(self):
        for n in range(20):
            self.put(f'{PLACES[0][1]}/own-{n}', f'own-{n}')
            self.put(f'package/skills/came-{n}', f'came-{n}')
        about = 'For a made-up report of the week with its sources, dates and names'
        self.listed(*({'name': f'own-{n}', 'source': 'openclaw-workspace', 'description': about} for n in range(20)),
                    *({'name': f'came-{n}', 'source': 'openclaw-bundled', 'description': about} for n in range(20)))
        said = self.of().skills
        self.assertIn('- own-3: For a made-up report of the week', said)
        self.assertIn('came-0, came-1, ', said)
        self.assertEqual(len(self.files(said)), 40)

    @unittest.skipUnless(shutil.which('openclaw'), 'needs OpenClaw')
    def test_the_same_as_openclaws_own_list(self):
        binary = shutil.which('openclaw')
        for n, (_, folder) in enumerate(PLACES):
            self.put(f'{folder}/s-{n}', f's-{n}')
        self.put(PLACES[3][1] + '/twice', 'twice')
        self.put(PLACES[0][1] + '/twice', 'twice')
        self.put(PLACES[0][1] + '/for-people', 'for-people', more='disable-model-invocation: true\n')
        self.put(PLACES[0][1] + '/needs', 'needs', more='metadata: {"openclaw": {"requires": {"bins": ["no-such-program"]}}}\n')
        self.openclaw({'skills': {'load': {'extraDirs': ['~/extra']}, 'entries': {'s-3': {'enabled': False}}}})
        env = {'PATH': os.environ['PATH'], 'HOME': self.home, 'NO_COLOR': '1'}
        ask = lambda *args: json.loads(subprocess.run([binary, 'skills', *args, '--json'], capture_output=True, text=True, timeout=120, env=env, cwd=self.home, check=True).stdout)  # noqa: E731
        rows = ask('list')['skills']
        self.listed(*rows)
        self.config['openclaw_package_dir'] = str(installer.openclaw_package_dir(binary))
        said = self.of()
        files = self.files(said.skills)
        self.assertEqual(said.keeps(['read']), [])
        self.assertEqual(sorted(files), sorted(r['name'] for r in rows if r['modelVisible'] and r['name'] != skill_list.ITS_BROWSER))
        self.assertTrue({'s-0', 's-1', 's-2', 's-4', 's-5', 'twice'} <= set(files) and not {'s-3', 'for-people', 'needs'} & set(files))
        for name in ('s-1', 's-5', 'twice', next(r['name'] for r in rows if r['modelVisible'] and r['bundled'])):
            self.assertEqual(os.path.realpath(files[name]), os.path.realpath(ask('info', name)['filePath']), name)

    def test_a_runs_instructions_list_them_only_when_it_can_open_them(self):
        switched = owner_settings.Settings()
        switched.skills = '- trips: Plan a trip (/skills/trips/SKILL.md)'
        kind, now = kinds.KINDS['preparation'], dt.datetime(2026, 12, 10, 9, tzinfo=dt.timezone.utc)
        said = runner.instructions(self.config, now, kind, switched)
        self.assertIn('## Skills\n- trips', said)
        self.assertGreater(said.index('Today is'), said.index('## Skills'))  # what changes every day comes last
        self.assertNotIn('## Skills', runner.instructions(self.config, now, dataclasses.replace(kind, tools=('assistant_signals',)), switched))

    def test_nothing_waits_for_the_list_once_openclaw_is_off(self):
        preparation = kinds.KINDS['preparation']
        self.openclaw({'gateway': {'auth': {'token': 'made-up'}}})  # its setup writes one: without it nobody can ask who has the browser
        for off, kept in ((None, True), (False, True), ('', True), (True, False), ('lean', False)):
            self.config.update(openclaw_off=off, own_loop_browser=True)
            found = self.of()
            self.assertEqual((bool(found.keeps(preparation.tools)), found.skills), (kept, ''), off)
        # The Machine's own don't come from that list: the app names them in the to-do's message, and `read` opens them
        file = self.put(PLACES[0][1] + '/the-machine/short-intro', 'short-intro')
        note = follow_ups.prep_skill_note([], [{'name': 'short-intro', 'slug': 'short-intro', 'description': 'How they introduce people', 'path': str(file)}])
        self.assertIn(f'{file.parent.parent}/<its folder, in brackets>/SKILL.md', note)
        self.assertIn('read', {t['name'] for t in tools.tools_for(preparation, found)})

    def test_a_skill_only_openclaw_can_open_is_named(self):
        switched = owner_settings.Settings()
        switched.skills_there, switched.openclaw = ['gone', 'lost'], True
        kind, now = kinds.KINDS['preparation'], dt.datetime(2026, 12, 10, 9, tzinfo=dt.timezone.utc)
        self.assertIn('## Skills\nOnly OpenClaw can open these: gone, lost. When this work needs one of them, give it to OpenClaw with hand_over.', runner.instructions(self.config, now, kind, switched))
        switched.openclaw = False  # nobody to give it to
        said = runner.instructions(self.config, now, kind, switched)
        self.assertIn('gone, lost. They can’t be read here.', said)
        self.assertNotIn('with hand_over', said)

    def test_a_kind_without_the_list_never_waits_for_it(self):
        self.assertTrue(owner_settings.of(self.config).keeps(('assistant_signals', 'read')))
        self.assertFalse(owner_settings.of(self.config, None, False).keeps(('assistant_signals', 'read')))

    def test_a_run_is_told_only_what_is_true_of_its_tools(self):
        kind, now = kinds.KINDS['preparation'], dt.datetime(2026, 12, 10, 9, tzinfo=dt.timezone.utc)
        told = lambda *more: runner.instructions(self.config, now, dataclasses.replace(kind, tools=('assistant_signals', *more)))[:1200]  # noqa: E731
        self.assertIn('one tool, assistant_signals; there is no browser, shell or file access', told())
        self.assertIn('There is no browser or shell,', told('read'))
        self.assertNotIn('one tool', told('read'))
        self.assertIn('goes on after this run', told('read', 'exec'))
        self.assertNotIn('There is no', told('read', 'exec', 'browser'))


if __name__ == '__main__':
    unittest.main()
