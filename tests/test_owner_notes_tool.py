"""owner_notes: a to-do's run in our own engine reads the owner's notes and documents without starting a program, through the same
actions and gates as the `assistant` commands (tests/test_obsidian.py, test_doc_pages.py), and is told of the tool instead of them."""
import json
import re
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.app import obsidian  # noqa: E402
from machine.engine.kinds import KINDS, rules  # noqa: E402
from machine.engine import tools as engine_tools  # noqa: E402
from machine.engine.tools import notes, owner_settings  # noqa: E402


class OwnerNotes(unittest.TestCase):
    def ask(self, answer=None, **params):
        asked = []
        run = SimpleNamespace(job='job1', act=lambda name, args: asked.append((name, args)) or (answer or {}))
        return notes.do(run, notes.NAME, params), asked

    def test_each_look_asks_what_its_command_asks(self):
        for params, action, args in (({'look': 'find_note', 'query': 'paint'}, 'note_find', {'words': 'paint'}),
                                     ({'look': 'note', 'id': 7}, 'note_read', {'id': 7}),
                                     ({'look': 'find_doc', 'query': 'plan'}, 'doc_find', {'words': 'plan'}),
                                     ({'look': 'doc', 'file': 'abc', 'range': 'A1:B2'}, 'doc_text', {'file_id': 'abc', 'range': 'A1:B2'}),
                                     ({'look': 'doc', 'event': 3}, 'doc_text', {'event_id': 3})):
            with self.subTest(params):
                self.assertEqual(self.ask(**params)[1], [(action, {**args, 'job_id': 'job1'})])

    def test_the_job_is_the_run_s_own(self):
        self.assertEqual(self.ask(look='find_note', query='x', job_id='other')[1][0][1]['job_id'], 'job1')

    def test_what_is_missing_is_said(self):
        for params in ({'look': 'find_note'}, {'look': 'delete', 'id': 1}, {}):
            with self.subTest(params), self.assertRaises(ValueError):
                self.ask(**params)

    def test_an_answer_names_the_tool_and_has_a_limit(self):
        said, _ = self.ask({'pages_note': obsidian.PAGES_FOUND}, look='find_note', query='x')
        self.assertIn('owner_notes look doc, file <file_id>', said)
        self.assertNotIn('assistant doc', said)
        self.assertIn('left out]', self.ask({'text': 'a' * 90_000}, look='doc', file='abc')[0][-60:])

    def test_only_a_to_do_of_an_owner_with_notes_has_it(self):
        def names(kind, *services):
            choices = owner_settings.of({'accounts': [{'id': s, 'service': s} for s in services]})
            return {t['name'] for t in engine_tools.tools_for(KINDS[kind], choices)}
        for service in ('obsidian', 'notion', 'docs'):
            self.assertIn('owner_notes', names('preparation', 'gmail', service))
        self.assertNotIn('owner_notes', names('preparation', 'gmail'))
        self.assertNotIn('owner_notes', names('review', 'notion'))

    def test_the_start_names_the_tool_where_the_app_named_the_command(self):
        source = '\n'.join((ROOT / f).read_text() for f in ('machine/app/obsidian.py', 'machine/sources/connectors.py'))
        there = re.findall(r"assistant (?:note-find '<[^>]*>'|note <id>|doc-find '<words>'|doc --file <[^>]*>) --job <job id>", source)
        self.assertEqual(len(there), 5, 'a start line names a command in words notes.COMMANDS may not know')
        said = rules.start('\n'.join(there), SimpleNamespace(notes=True, lookups=()))
        self.assertNotIn('assistant ', said)
        self.assertEqual(rules.start('\n'.join(there), SimpleNamespace(notes=False, lookups=())), '\n'.join(there))


if __name__ == '__main__':
    unittest.main()
