"""The app's Python files compiled ahead, so the service's first start reads them instead of compiling every module (about
5 seconds of a first start). With the Python the service runs on and in the folder it runs from (installer.py's unit), so
what is written here is what it reads. Never fatal: the service compiles what is missing itself."""
import re

BESIDE_SECONDS = 60  # a second or so for what one release changed


def compile_app(run, say, python, root, beside=False):
    """beside: an update, while the version before still answers: one core at a low priority, and only so long
    (BESIDE_SECONDS); what it got done counts. Else (a first install, nobody waits for a page) on every core."""
    # Only below the app: it may itself live in a folder named so
    skip = '^' + re.escape(str(root)) + r'/(.*/)?(tests|evals|sandbox|node_modules|\.git|\.venvs?)/'
    first, jobs, limit = (['nice', '-n', '10'], '1', BESIDE_SECONDS) if beside else ([], '0', 300)
    result = run([*first, python, '-m', 'compileall', '-q', '-j', jobs, '-x', skip, str(root)], timeout=limit)
    if beside and result.returncode:
        say('  note: not everything was compiled ahead; the service does the rest as it starts')
    return result.returncode == 0
