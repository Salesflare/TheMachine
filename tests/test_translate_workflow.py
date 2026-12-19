"""The daily translation (.github/workflows/translate.yml) never pushes translations built on a main that moved on.

A run that queued behind the last one built on main without that run's pull request, translated the same strings again,
and pushed after that pull request merged: the new pull request conflicted with main, GitHub started no tests for it,
and it could never merge. These tests run the step's own shell against a scratch repository whose main moves."""
import os
import pathlib
import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
FLOW = ROOT / '.github/workflows/translate.yml'


def steps():
    """name -> the step's text, in order (the checkout step is named by its action)."""
    text = FLOW.read_text()
    jobs = text[text.index('\n    steps:\n'):text.index('\n  failed:\n')]
    out = {}
    for part in re.split(r'\n      - ', jobs)[1:]:
        name = re.match(r'(?:name: (.+)|uses: (\S+))', part)
        out[name.group(1) or name.group(2).split('@')[0]] = part
    return out


def run_block(step):
    return textwrap.dedent(step[step.index('run: |\n') + len('run: |\n'):])


def git(cwd, *args):
    return subprocess.run(['git', *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


class TranslateWorkflowTest(unittest.TestCase):
    def test_waits_for_the_open_pull_request_before_checking_out(self):
        names = list(steps())
        self.assertLess(names.index('Let the open pull request merge first'), names.index('actions/checkout'))
        wait = steps()['Let the open pull request merge first']
        self.assertIn('select(.autoMergeRequest != null or .isInMergeQueue)', wait)  # a queued branch refuses every push
        self.assertIn('seq 1 120', wait)  # bounded: then this run replaces it, as before

    def test_push_runs_on_english_only(self):
        # The run's own pull request changes docs/help/<code>/ and i18n/<code>.json: a filter matching those would loop
        text = FLOW.read_text()
        self.assertIn("paths: ['docs/help/*.md', 'i18n/en.json']", text)
        self.assertNotIn('docs/help/**', text)
        todo = steps()['Anything to translate']
        self.assertIn('[ "$EVENT" = push ] && python3 scripts/translate.py all --check', todo)
        self.assertIn('if: steps.todo.outputs.go', steps()['Translate what is missing'])

    def test_approve_loop_names_a_conflict(self):
        pr = steps()['Open or update the pull request']
        self.assertIn('[ "$mergeable" = CONFLICTING ]', pr)
        self.assertIn('conflicts with main', pr)
        self.assertLess(pr.index('git fetch --quiet --no-tags origin main'), pr.index('git push'))

    @unittest.skipUnless(shutil.which('bash'), 'needs bash')
    def test_a_push_refused_by_the_merge_queue_leaves_the_work_to_the_next_run(self):
        # The last run's pull request entered the merge queue just after the wait step looked: the push is refused,
        # and the run ends green with a notice instead of red. Any other refused push still fails.
        pr = run_block(steps()['Open or update the pull request'])
        block = pr[pr.index('seen=$('):pr.index('title=')]
        stubs = 'git() { [ "$1" != push ]; }\ngh() { echo "$QUEUED"; }\n'
        for queued, code, notice in (('3326', 0, True), ('', 1, False)):
            with self.subTest(queued=queued):
                out = subprocess.run(['bash', '-e', '-c', stubs + block + 'echo PR\n'], capture_output=True, text=True,
                                     env={**os.environ, 'QUEUED': queued, 'GITHUB_REPOSITORY': 'o/r', 'GH_TOKEN': 'x'})
                self.assertEqual(out.returncode, code, out.stderr)
                self.assertEqual('::notice::#3326 is in the merge queue' in out.stdout, notice)
                self.assertNotIn('PR', out.stdout)

    @unittest.skipUnless(shutil.which('bash') and shutil.which('git'), 'needs bash and git')
    def test_step_scripts_parse(self):
        for name, step in steps().items():
            if 'run: |' in step:
                script = re.sub(r'\$\{\{[^}]*\}\}', 'x', run_block(step))
                subprocess.run(['bash', '-n'], input=script, text=True, check=True)

    def rebuild(self, main_change, before=None, event='push'):
        """The step's rebuild-on-main part, on a scratch clone whose main gets main_change after the run checked out.
        event: what started the run; never the one this test run itself was started by.
        Returns (clone, main's head, the script's output)."""
        pr = run_block(steps()['Open or update the pull request'])
        start = pr.index('git fetch --quiet --no-tags origin main')
        block = pr[start:pr.index('\nfi\n', start) + 4]
        tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        origin, work = tmp / 'origin', tmp / 'work'
        subprocess.run(['git', 'init', '-q', '-b', 'main', str(origin)], check=True)
        for path, text in {
            'i18n/de.json': '{"a": "A"}\n',
            'docs/help/de/start.md': '# Start\n',
            # stand-ins: the translator writes the missing key; the checks pass
            # and an English help article without its translation gets one
            'scripts/translate.py': "import pathlib\np = pathlib.Path('i18n/de.json')\n"
                                    "if '\"b\"' not in p.read_text(): p.write_text(p.read_text()[:-2] + ', \"b\": \"B (again)\"}\\n')\n"
                                    "en, de = pathlib.Path('docs/help/notes.md'), pathlib.Path('docs/help/de/notes.md')\n"
                                    "if en.exists() and (not de.exists() or en.read_text() not in de.read_text()):\n"
                                    "    de.write_text('Notizen: ' + en.read_text())\n",
            'scripts/changelog.py': "import pathlib, sys\np = pathlib.Path('docs/changelog.md')\np.write_text(p.read_text() + sys.argv[1] + '\\n')\n",
            'docs/changelog.md': '# Changelog\n',
            'docs/changelog.json': '{}\n',
            'docs/changelog/week.md': '# Week\n',
            'scripts/changelog_days.json': '{}\n',
            'scripts/changelog_weeks.json': '{}\n',
            'scripts/help_check.py': '',
            'tests/test_i18n.py': 'import unittest\n\n\nclass T(unittest.TestCase):\n    def test_ok(self):\n        pass\n',
        }.items():
            (origin / path).parent.mkdir(parents=True, exist_ok=True)
            (origin / path).write_text(text)
        for args in (('config', 'user.name', 't'), ('config', 'user.email', 't@example.invalid'), ('add', '-A'), ('commit', '-qm', 'start')):
            git(origin, *args)
        if before:
            before(origin)
        subprocess.run(['git', 'clone', '-q', str(origin), str(work)], check=True)
        git(work, 'config', 'user.name', 't')
        git(work, 'config', 'user.email', 't@example.invalid')
        git(work, 'switch', '-q', '-C', 'translate/daily')
        (work / 'i18n/de.json').write_text('{"a": "A", "b": "B"}\n')  # this run's translation
        git(work, 'commit', '-qam', 'translations')
        main_change(origin)
        out = subprocess.run(['bash', '-e', '-c', block + 'echo PUSH\n'], cwd=work, capture_output=True, text=True,
                             env={**os.environ, 'GITHUB_EVENT_NAME': event})
        self.assertEqual(out.returncode, 0, out.stderr)
        return work, git(origin, 'rev-parse', 'main'), out.stdout

    def test_main_moved_elsewhere_rebases_onto_it(self):
        def other(origin):
            (origin / 'notes.txt').write_text('x\n')
            git(origin, 'add', '-A')
            git(origin, 'commit', '-qm', 'other')
        work, main, out = self.rebuild(other)
        self.assertEqual(git(work, 'rev-parse', 'HEAD~1'), main)
        self.assertIn('"b": "B"', (work / 'i18n/de.json').read_text())
        self.assertIn('PUSH', out)

    def test_main_changed_english_this_run_translated_translates_it_again(self):
        # The run translated an article, then a merged pull request changed its English: the rebase goes through (other
        # files), and without translating again the pull request carried the old English's translation, out of date.
        def english(origin):
            (origin / 'docs/help/notes.md').write_text('new\n')
            git(origin, 'add', '-A')
            git(origin, 'commit', '-qm', 'the English changed')

        def build(origin):
            (origin / 'docs/help/notes.md').write_text('old\n')
            (origin / 'docs/help/de/notes.md').write_text('Notizen: old\n')
            git(origin, 'add', '-A')
            git(origin, 'commit', '-qm', 'an article')
        work, main, out = self.rebuild(english, before=build)
        self.assertNotIn('translating again', out)  # no conflict: the rebase went through
        self.assertEqual(git(work, 'rev-parse', 'HEAD~1'), main)
        self.assertEqual((work / 'docs/help/de/notes.md').read_text(), 'Notizen: new\n')
        self.assertIn('"b": "B"', (work / 'i18n/de.json').read_text())
        self.assertIn('PUSH', out)

    def test_main_changed_the_same_files_translates_again_on_it(self):
        def same(origin):
            (origin / 'i18n/de.json').write_text('{"a": "A", "c": "C"}\n')
            git(origin, 'commit', '-qam', 'the last run merged')
        work, main, out = self.rebuild(same)
        self.assertIn('translating again', out)
        self.assertEqual(git(work, 'rev-parse', 'HEAD~1'), main)
        self.assertEqual((work / 'i18n/de.json').read_text(), '{"a": "A", "c": "C", "b": "B (again)"}\n')
        self.assertNotIn('<<<<<<<', (work / 'i18n/de.json').read_text())

    def test_the_daily_run_renders_the_changelog_on_the_new_main_and_a_push_run_does_not(self):
        def other(origin):
            (origin / 'notes.txt').write_text('x\n')
            git(origin, 'add', '-A')
            git(origin, 'commit', '-qm', 'other')

        def same(origin):
            (origin / 'i18n/de.json').write_text('{"a": "A", "c": "C"}\n')
            git(origin, 'commit', '-qam', 'the last run merged')
        for event in ('schedule', 'workflow_dispatch'):
            for change, calls in ((other, 'render\n'), (same, 'update\nrender\n')):
                with self.subTest(event=event, calls=calls):
                    work, main, _ = self.rebuild(change, event=event)
                    self.assertEqual(git(work, 'rev-parse', 'HEAD~1'), main)
                    self.assertEqual(git(work, 'show', 'HEAD:docs/changelog.md'), ('# Changelog\n' + calls).strip())
        work, _, _ = self.rebuild(other)
        self.assertEqual(git(work, 'show', 'HEAD:docs/changelog.md'), '# Changelog')

    def test_main_has_it_all_already_pushes_nothing(self):
        def merged(origin):
            (origin / 'i18n/de.json').write_text('{"a": "A", "b": "B"}\n')
            git(origin, 'commit', '-qam', 'the last run merged')
        work, main, out = self.rebuild(merged)
        self.assertIn('nothing to push', out)
        self.assertNotIn('PUSH', out)
        self.assertEqual(git(work, 'rev-parse', 'HEAD'), main)


if __name__ == '__main__':
    unittest.main()
