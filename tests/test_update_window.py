"""scripts/update_window.py on a made-up app of three files: it sees a late import that an update breaks, reads HEAD in the
clone and not in its scratch worktree, and refuses to compare a release with itself."""
import contextlib
import io
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts import update_window

ENTRIES = {'service': ['service']}


class UpdateWindow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.clone = Path(tmp.name)
        self.git('init', '-q')
        self.write('service.py', 'def press():\n    import letters\n    return letters.A\n')
        self.write('letters.py', 'A = 1\n')
        self.commit('first')
        self.write('other.py', 'B = 2\n')
        self.commit('same')
        self.git('mv', 'letters.py', 'moved_letters.py')
        self.commit('moved')

    def git(self, *args):
        subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@example.com', '-c', 'commit.gpgsign=false', *args],
                       cwd=self.clone, check=True, capture_output=True)

    def write(self, name, text):
        (self.clone / name).write_text(text)

    def commit(self, tag):
        self.git('add', '-A')
        self.git('commit', '-qm', tag)
        self.git('tag', tag)

    def check(self, old, new):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            return update_window.check(self.clone, old, new, ENTRIES), out.getvalue()

    def test_a_late_import_the_update_breaks_is_found(self):
        bad, out = self.check('first', 'HEAD')  # HEAD is the clone's, not the scratch worktree's own old release
        self.assertEqual(bad, 1, out)
        self.assertIn("press | import letters | ModuleNotFoundError: No module named 'letters'", out)

    def test_an_update_that_keeps_the_module_breaks_nothing(self):
        self.assertEqual(self.check('first', 'same')[0], 0)

    def test_the_same_files_twice_are_refused(self):
        for old, new in (('moved', 'moved'), ('moved', 'HEAD')):
            with self.subTest(old=old, new=new), self.assertRaisesRegex(SystemExit, 'checks nothing'):
                self.check(old, new)


if __name__ == '__main__':
    unittest.main()
