"""scripts/new_connector.py: what it writes is a connector that loads, reads with its own fixture tests passing, and
names its article; it never overwrites and takes only a module name."""
import contextlib
import importlib.util
import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('new_connector', ROOT / 'scripts/new_connector.py')
new_connector = importlib.util.module_from_spec(spec)
spec.loader.exec_module(new_connector)


class NewConnector(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def run_script(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = new_connector.main(list(argv), root=self.root)
        return code, out.getvalue()

    def test_it_writes_a_connector_whose_own_tests_pass(self):
        code, out = self.run_script('acme_notes', '--name', 'Acme Notes')
        self.assertEqual(code, 0)
        for path in ('connectors/acme_notes.py', 'tests/test_connector_acme_notes.py', 'docs/help/acme-notes.md'):
            self.assertTrue((self.root / path).is_file(), path)
            self.assertIn(path, out)
        self.assertIn('covers: connector:acme_notes', (self.root / 'docs/help/acme-notes.md').read_text())
        self.assertIn("'label': 'Acme Notes'", (self.root / 'connectors/acme_notes.py').read_text())
        # connectors/ is a namespace package, so the written one imports next to the shipped ones
        env = {**os.environ, 'PYTHONPATH': os.pathsep.join([str(self.root), str(ROOT)])}
        ran = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', str(self.root / 'tests'),
                              '-p', 'test_connector_acme_notes.py'], cwd=ROOT, env=env, capture_output=True, text=True, timeout=120)
        self.assertEqual(ran.returncode, 0, ran.stderr[-2000:])
        self.assertIn('Ran 3 tests', ran.stderr)

    def test_it_never_overwrites(self):
        (self.root / 'connectors').mkdir()
        (self.root / 'connectors/acme.py').write_text('kept')
        with self.assertRaises(SystemExit):
            self.run_script('acme')
        self.assertEqual((self.root / 'connectors/acme.py').read_text(), 'kept')
        self.assertFalse((self.root / 'tests').exists())

    def test_only_a_module_name_and_a_plain_name(self):
        for argv in (['Acme'], ['acme-notes'], ['../acme'], ['a'], ['acme', '--name', "Acme's"], ['acme', '--name', 'A{x}']):
            with self.subTest(argv=argv), self.assertRaises(SystemExit):
                self.run_script(*argv)
        self.assertEqual(list(self.root.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
