"""An update under a running service: does anything it imports late fail once the files have changed?

    python3 scripts/update_window.py <old rev> [<new rev>, HEAD by default]

A service goes on running the release before an update until its restart, while its files are already the new ones. In a
scratch worktree at the old rev, for each long-running Python process: load it as it runs, move the files to the new rev
under it (as scripts/release.py does), then run every import statement the loaded code still has inside its functions,
each in a fork. Prints the ones that fail, with the function they are in; a control run without the move leaves out what
failed already (an optional package). The imports include those by name: __import__ and import_module of a constant, and
the table in machine/todo_kinds.py. And at the new rev, no __import__('a.b.c') without a fromlist: it answers with a, so
the import works and its use fails. Run it for each move of a module, from the last release and from the oldest one a
Machine still runs. Two names for the same commit are refused: nothing would change, so nothing could fail."""
import ast
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ENTRIES = {'service': ['assistant', 'machine.main'], 'telegram mirror': ['telegram_mirror'], 'signal mirror': ['signal_mirror'],
           'update': ['scripts.release']}

INNER = r'''
import ast, importlib, json, os, subprocess, sys
from pathlib import Path
root, new, entries = Path(sys.argv[1]), sys.argv[2], json.loads(sys.argv[3])
sys.path.insert(0, str(root))
os.environ['THE_MACHINE_SANDBOX'] = '1'
os.chdir(root)
for entry in entries:
    importlib.import_module(entry)
ours = {n: m.__file__ for n, m in list(sys.modules.items()) if str(getattr(m, '__file__', None) or '').startswith(str(root) + os.sep)}
late = []
for name, file in sorted(ours.items()):
    tree = ast.parse(Path(file).read_text())
    for fn in ast.walk(tree):
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for node in ast.walk(fn):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    late.append((name, fn.name, ast.unparse(node)))
                elif isinstance(node, ast.Call) and node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str) \
                        and (getattr(node.func, 'id', '') == '__import__' or getattr(node.func, 'attr', '') == 'import_module'):
                    late.append((name, fn.name, f'__import__({node.args[0].value!r})'))
if 'machine.todo_kinds' in sys.modules:  # modules it imports by the name in its table
    late += [('machine.todo_kinds', 'code', f'__import__({k.module!r})') for k in sys.modules['machine.todo_kinds'].KINDS]
late = sorted(set(late))
if new != '-':
    subprocess.run(['git', 'reset', '--keep', '-q', new], cwd=root, check=True)
assert new == '-' or subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=root, capture_output=True, text=True).stdout.strip() == new, 'the checkout did not move'
importlib.invalidate_caches()
failed = []
for name, fn, code in late:
    pid = os.fork()
    if not pid:
        null = os.open(os.devnull, os.O_WRONLY); os.dup2(null, 1); os.dup2(null, 2)
        try:
            exec(code, {'__name__': name, '__package__': name.rpartition('.')[0]})
        except BaseException as error:
            Path(sys.argv[4]).write_text(f'{type(error).__name__}: {error}')
            os._exit(1)
        os._exit(0)
    if os.waitpid(pid, 0)[1]:
        failed.append([name, fn, code, Path(sys.argv[4]).read_text()])
print(json.dumps({'loaded': len(ours), 'late': len(late), 'failed': failed, 'modules': sorted(ours)}))
'''


def run(clone, old, new, entries):
    with tempfile.TemporaryDirectory() as tmp:
        tree, home = Path(tmp) / 'app', Path(tmp) / 'home'
        home.mkdir()
        subprocess.run(['git', 'worktree', 'add', '--detach', '-q', str(tree), old], cwd=clone, check=True)
        try:
            done = subprocess.run(['nice', '-n', '19', sys.executable, '-c', INNER, str(tree), new, json.dumps(entries), str(Path(tmp) / 'why')],
                                  env={**os.environ, 'HOME': str(home), 'PYTHONDONTWRITEBYTECODE': '1'}, capture_output=True, text=True)
            if done.returncode:
                sys.exit(done.stderr[-3000:])
            return json.loads(done.stdout.splitlines()[-1])
        finally:
            subprocess.run(['git', 'worktree', 'remove', '--force', str(tree)], cwd=clone)


def top_packages(clone, rev):
    """Each __import__ of a dotted name without a fromlist, in our Python at rev."""
    names = subprocess.run(['git', 'grep', '-lF', '__import__(', rev, '--', '*.py'], cwd=clone, capture_output=True, text=True).stdout.split()
    for name in names:
        text = subprocess.run(['git', 'show', name], cwd=clone, capture_output=True, text=True, check=True).stdout
        for node in ast.walk(ast.parse(text)):
            if (isinstance(node, ast.Call) and getattr(node.func, 'id', '') == '__import__' and node.args and isinstance(node.args[0], ast.Constant)
                    and '.' in str(node.args[0].value) and len(node.args) < 4 and not any(k.arg == 'fromlist' for k in node.keywords)):
                yield f'{name.split(":", 1)[1]}:{node.lineno}: {ast.unparse(node)}'


def commit(clone, rev):
    """The commit a rev names in the clone: inside the scratch worktree a name like HEAD is the old release itself."""
    return subprocess.run(['git', 'rev-parse', '--verify', '--end-of-options', rev + '^{commit}'], cwd=clone, capture_output=True, text=True, check=True).stdout.strip()


def check(clone, old, new, entries=ENTRIES):
    """How many of the old rev's late imports fail at the new one, printed."""
    old, new = commit(clone, old), commit(clone, new)
    if old == new:
        raise SystemExit(f'both are {old[:12]}: the files would not change, so this checks nothing')
    dotted = list(top_packages(clone, new))
    bad = len(dotted)
    print(f'{len(dotted)} __import__ of a dotted name that answers with its top package')
    for line in dotted:
        print('   |', line)
    for what, modules in entries.items():
        before = {tuple(f[:3]) for f in run(clone, old, '-', modules)['failed']}
        got = run(clone, old, new, modules)
        fresh = [f for f in got['failed'] if tuple(f[:3]) not in before]
        bad += len(fresh)
        print(f'{what}: {got["loaded"]} of our modules loaded, {got["late"]} late imports, {len(before)} failed before the move too, '
              f'{len(fresh)} fail because of it')
        for f in fresh:
            print('  ', *f, sep=' | ')
    return bad


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    sys.exit(bool(check(Path(__file__).resolve().parent.parent, sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else 'HEAD')))
