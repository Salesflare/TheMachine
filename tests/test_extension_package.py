"""The browser extensions' store packages (extension/package.py, extension/tasks/package.py) carry no comments of ours, and
still hold every file they run."""
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'extension'))
from plain import comments, plain  # noqa: E402


class ExtensionPackage(unittest.TestCase):
    def test_packages_have_no_comments_and_keep_their_lines(self):
        for script, count in (('extension/package.py', 3), ('extension/tasks/package.py', 1), ('extension/ai-chats/package.py', 1)):
            with tempfile.TemporaryDirectory() as out:
                subprocess.run([sys.executable, str(ROOT / script), out], check=True, capture_output=True)
                made = sorted(pathlib.Path(out).glob('*.zip'))
                self.assertEqual(len(made), count)
                for path in made:
                    with zipfile.ZipFile(path) as archive:
                        self.assertIn('manifest.json', archive.namelist())
                        for name in archive.namelist():
                            if not name.endswith(('.js', '.css')):
                                continue
                            text = archive.read(name).decode()
                            found = (comments.script_comments if name.endswith('.js') else comments.style_comments)(text)
                            self.assertEqual([text[a:b] for a, b in found], [], f'{path.name}: {name}')
                            source = ROOT / pathlib.Path(script).parent / name
                            source = source if source.exists() else ROOT / 'extension' / name
                            self.assertEqual(text.count('\n'), source.read_text().count('\n'), name)

    def test_the_edge_package_never_says_chrome(self):
        # In code only, never shown here: the user agent's word, the name for any other browser, the command table's note
        code = ("the person's Chrome (extension/control.js)", "(agent.match(/Chrome\\/[\\d.]+/) || ['Chrome'])",
                "/Vivaldi\\//.test(ua) ? 'Vivaldi' : 'Chrome'")
        with tempfile.TemporaryDirectory() as out:
            subprocess.run([sys.executable, str(ROOT / 'extension/package.py'), out], check=True, capture_output=True)
            files = {}
            for target in ('edge', 'chrome'):
                [path] = pathlib.Path(out).glob(f'*-{target}-*.zip')
                with zipfile.ZipFile(path) as archive:
                    files[target] = {n: archive.read(n).decode() for n in archive.namelist() if not n.endswith('.png')}
        for name, text in files['edge'].items():
            for known in code:
                text = text.replace(known, '')
            self.assertEqual([line.strip() for line in text.splitlines() if re.search(r'\bChrome\b', line)], [], name)
        self.assertIn("'Your Machine is using Edge'", files['edge']['control.js'])
        self.assertIn('Your Machine is browsing in Edge now', files['edge']['popup.js'])
        self.assertIn('Your Machine is browsing in this Chrome now', files['chrome']['popup.js'])
        self.assertNotIn('Edge', files['chrome']['manifest.json'])

    def test_a_file_it_cannot_read_fails_the_build(self):
        with self.assertRaises(SystemExit):
            plain('a.js', b"const a = 'open\n")

    def test_the_release_checks_out_what_the_packages_need(self):
        self.assertIn('machine/web/comments.py', (ROOT / '.github/workflows/desktop.yml').read_text())


if __name__ == '__main__':
    unittest.main()
